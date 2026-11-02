"""Loopback-only server for the generated knowledge viewer and safe card removal."""
from __future__ import annotations

import html
import json
import mimetypes
import os
import re
import secrets
import shutil
import sys
import threading
import time
import uuid
from collections import deque
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path, PurePosixPath
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, quote, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from aimemory.common import CATEGORIES, contains_reference, digest, document, inside, json_write, mutation, now, relative
from aimemory.deletion_cleanup import prune_card_references, restore_card_references, stale_page_snapshots
from aimemory.graph import cards, curated_documents, export_graph, index_status, sync, wait_for_index
from aimemory.reader import Snapshot, SnapshotUnavailable, file_sha256, purge_snapshots, source_entries, status as reader_status
from aimemory import reading_state, state_manager, state_store

HOST = "127.0.0.1"
PORT = 8762
API_VERSION = 7
TRASH = ROOT / "storage/trash"
JOBS = ROOT / "storage/delete-jobs"
AUDIT_LOG = ROOT / "storage/deletion-log.jsonl"
LOCK_PATH = ROOT / "storage/.memory.lock"
JOB_LOCK = threading.Lock()
AUDIT_LOCK = threading.Lock()
QUEUE_CONDITION = threading.Condition()
PENDING_JOBS = deque()
QUEUE_WORKER = None
ACTIVE_QUEUE_JOB = None


def tailscale_access(root):
    path = Path(root) / 'storage/runtime/reader-access.json'
    try:
        if path.is_symlink() or not path.is_file():
            return None
        value = json.loads(path.read_text(encoding='utf-8'))
        if not isinstance(value, dict):
            return None
        host, users = value.get('serve_host'), value.get('allowed_users')
        if (set(value) != {'schema_version', 'serve_host', 'allowed_users'} or value.get('schema_version') != 1 or
                not isinstance(host, str) or not re.fullmatch(r'[a-z0-9.-]+\.ts\.net', host) or
                not isinstance(users, list) or not users or
                any(not isinstance(user, str) or not re.fullmatch(r'[^\s@]+@[^\s@]+', user) for user in users)):
            return None
        return host, frozenset(user.lower() for user in users)
    except (OSError, ValueError, TypeError):
        return None


def source_catalog(documents):
    catalog = {}
    for card in documents:
        sources = []
        for entry in source_entries(ROOT, card):
            source_id = digest(entry['path'])[:32]
            sources.append({'id': source_id, 'name': entry['name']})
            catalog.setdefault(source_id, entry)
        card['sources'] = sources
    return catalog


def title_from(text: str, path: Path) -> str:
    match = re.search(r"^#\s+(.+)$", text, re.M)
    return match.group(1).strip() if match else path.stem


def relation_impact(root: Path, card_path: str) -> dict:
    """Count card-local edges and entities that have evidence in other cards."""
    refs: dict[str, set[str]] = {}
    selected_nodes: set[str] = set()
    selected_edges = 0
    for card in cards(root):
        match = re.search(r"```knowledge-graph\s*\n(.*?)\n```", card["text"], re.S)
        if not match:
            continue
        graph = json.loads(match.group(1))
        local = {node["id"] for node in graph.get("nodes", [])}
        for node_id in local:
            refs.setdefault(node_id, set()).add(card["path"])
        if card["path"] == card_path:
            selected_nodes = local
            selected_edges = len(graph.get("edges", []))
    shared = {node_id for node_id in selected_nodes if len(refs.get(node_id, ())) > 1}
    return {
        "edges_removed": selected_edges,
        "unique_entities_removed": len(selected_nodes - shared),
        "shared_entities_retained": len(shared),
    }


def append_audit(event: dict) -> None:
    with AUDIT_LOCK:
        AUDIT_LOG.parent.mkdir(parents=True, exist_ok=True)
        with AUDIT_LOG.open("a", encoding="utf-8", newline="\n") as stream:
            stream.write(json.dumps(event, ensure_ascii=False, separators=(",", ":")) + "\n")
            stream.flush()
            os.fsync(stream.fileno())


def append_audit_once(event: dict) -> None:
    with AUDIT_LOCK:
        state_manager.append_audit_once(ROOT, event, AUDIT_LOG)


def persist_job(job: dict) -> None:
    JOBS.mkdir(parents=True, exist_ok=True)
    json_write(JOBS / f"{job['id']}.json", job)


def set_job(jobs: dict, job_id: str, **updates) -> dict:
    with JOB_LOCK:
        job = {**jobs[job_id], **updates, "updated_at": now()}
        jobs[job_id] = job
    try:
        persist_job(job)
    except OSError:
        # The canonical transaction and its trash manifest remain authoritative.
        pass
    return job


def retry_at_for_sync_job(job: dict) -> str:
    attempt = max(1, int(job.get("sync_attempt", 1)))
    delay = min(300, 5 * 2 ** min(attempt - 1, 6))
    return (datetime.now(timezone.utc) + timedelta(seconds=delay)).isoformat()



INTERRUPTED_JOB_STATUSES = {"moving", "indexing", "rolling_back", "restoring", "purging"}


def public_job(job: dict) -> dict:
    return {key: value for key, value in job.items() if key != "queue_request"}


def completed_trash_manifest_paths() -> list[Path]:
    paths = []
    for candidate in TRASH.glob("*/deletion.json"):
        try:
            entry = json.loads(candidate.read_text(encoding="utf-8"))
            if entry.get("status") == "completed" and inside(ROOT, entry.get("trash_path", "")).is_file():
                paths.append(candidate)
        except (OSError, ValueError, json.JSONDecodeError):
            continue
    return paths


def queue_task_from_job(job: dict) -> dict:
    request = job.get("queue_request")
    if not isinstance(request, dict) or not isinstance(request.get("payload"), dict):
        raise ValueError("任务缺少可恢复的队列请求")
    operation = job.get("operation")
    payload = request["payload"]
    task = {"job_id": job["id"], "operation": operation, "payload": payload}
    if operation == "delete":
        return task
    if operation == "restore":
        task["restore_path"] = restore_manifest_path(payload.get("id", ""))
        return task
    if operation == "purge":
        raw_paths = request.get("manifest_paths")
        task["manifest_paths"] = None if request.get("all") is True else [
            inside(ROOT, raw_path) for raw_path in (raw_paths or [])
        ]
        return task
    raise ValueError("未知的队列任务类型")


def insert_pending_task(task: dict) -> None:
    if task["operation"] == "purge":
        position = 0
        while position < len(PENDING_JOBS) and PENDING_JOBS[position]["operation"] == "purge":
            position += 1
        PENDING_JOBS.insert(position, task)
    else:
        PENDING_JOBS.append(task)


def ensure_queue_worker(jobs: dict) -> None:
    global QUEUE_WORKER
    with QUEUE_CONDITION:
        if QUEUE_WORKER is None or not QUEUE_WORKER.is_alive():
            QUEUE_WORKER = threading.Thread(target=process_job_queue, args=(jobs,), daemon=True)
            QUEUE_WORKER.start()
        QUEUE_CONDITION.notify_all()


def enqueue_task(task: dict, jobs: dict) -> None:
    with QUEUE_CONDITION:
        insert_pending_task(task)
        QUEUE_CONDITION.notify_all()
    ensure_queue_worker(jobs)


def queue_snapshot(jobs: dict) -> list[dict]:
    with QUEUE_CONDITION:
        active_id = ACTIVE_QUEUE_JOB
        pending_ids = [task["job_id"] for task in PENDING_JOBS]
    with JOB_LOCK:
        snapshot = {job_id: dict(job) for job_id, job in jobs.items()}
    result = []
    ordered_ids = ([active_id] if active_id else []) + pending_ids
    position = 0
    for job_id in ordered_ids:
        job = snapshot.get(job_id)
        if not job or job.get("operation") != "delete":
            continue
        position += 1
        item = public_job(job)
        if job_id != active_id:
            item["queue_position"] = position
        result.append(item)
    seen = {job["id"] for job in result}
    recoveries = [
        job for job in snapshot.values()
        if job.get("operation") == "delete"
        and job.get("status") == "recovery_required"
        and job.get("id") not in seen
    ]
    result.extend(public_job(job) for job in sorted(recoveries, key=lambda item: item.get("updated_at", "")))
    return result


def load_persisted_jobs(jobs: dict) -> None:
    JOBS.mkdir(parents=True, exist_ok=True)
    queued = []
    for job_file in JOBS.glob("*.json"):
        try:
            job = json.loads(job_file.read_text(encoding="utf-8"))
            if not isinstance(job, dict) or not re.fullmatch(r"[a-f0-9]{32}", str(job.get("id", ""))):
                continue
            with JOB_LOCK:
                jobs[job["id"]] = job
            if job.get("status") == "queued":
                queued.append(job)
            elif job.get("status") in INTERRUPTED_JOB_STATUSES:
                set_job(jobs, job["id"], status="recovery_required",
                        message="服务重启时任务仍在处理中，请核对卡片、回收站与索引状态",
                        error="服务重启导致任务中断；为避免重复移动或清理，未自动重放")
        except (OSError, ValueError, json.JSONDecodeError):
            continue
    tasks = []
    for job in sorted(queued, key=lambda item: item.get("created_at", "")):
        try:
            tasks.append(queue_task_from_job(job))
        except (ValueError, OSError) as error:
            set_job(jobs, job["id"], status="failed", message="队列任务无法恢复", error=str(error))
    with QUEUE_CONDITION:
        for task in tasks:
            insert_pending_task(task)


def process_job_queue(jobs: dict) -> None:
    global ACTIVE_QUEUE_JOB
    while True:
        with QUEUE_CONDITION:
            while not PENDING_JOBS:
                QUEUE_CONDITION.wait()
            LOCK_PATH.parent.mkdir(parents=True, exist_ok=True)
            try:
                lock_stream = LOCK_PATH.open("x", encoding="utf-8")
            except FileExistsError:
                QUEUE_CONDITION.wait(timeout=1)
                continue
            task = PENDING_JOBS.popleft()
            ACTIVE_QUEUE_JOB = task["job_id"]
        handed_off = False
        try:
            lock_stream.write(str(os.getpid()))
            lock_stream.flush()
            handed_off = True
            if task["operation"] == "delete":
                run_delete(jobs, task["job_id"], task["payload"], lock_stream)
            elif task["operation"] == "restore":
                run_restore(jobs, task["job_id"], task["restore_path"], lock_stream)
            else:
                run_purge(jobs, task["job_id"], task["manifest_paths"], lock_stream)
        except Exception as error:
            set_job(jobs, task["job_id"], status="failed", message="队列任务未完成", error=str(error))
            if not handed_off:
                try:
                    lock_stream.close()
                finally:
                    LOCK_PATH.unlink(missing_ok=True)
        finally:
            with QUEUE_CONDITION:
                if ACTIVE_QUEUE_JOB == task["job_id"]:
                    ACTIVE_QUEUE_JOB = None
                QUEUE_CONDITION.notify_all()


def reference_cleanup_allows_hash_refresh(card_path: str, previous_sha: str, current_sha: str) -> bool:
    if not re.fullmatch(r"[a-f0-9]{64}", str(previous_sha)) or not re.fullmatch(r"[a-f0-9]{64}", str(current_sha)):
        return False
    transitions: dict[str, set[str]] = {}
    for manifest_path in TRASH.glob("*/deletion.json"):
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, ValueError, json.JSONDecodeError):
            continue
        for change in manifest.get("reference_cleanup", []):
            if not isinstance(change, dict) or change.get("path") != card_path:
                continue
            before = change.get("before_sha256")
            after = change.get("after_sha256")
            if re.fullmatch(r"[a-f0-9]{64}", str(before)) and re.fullmatch(r"[a-f0-9]{64}", str(after)):
                transitions.setdefault(before, set()).add(after)
    pending = [previous_sha]
    visited = set()
    while pending:
        digest_value = pending.pop()
        if digest_value == current_sha:
            return True
        if digest_value in visited:
            continue
        visited.add(digest_value)
        pending.extend(transitions.get(digest_value, ()))
    return False


def validate_delete_request(payload: dict, expected_card_id: str | None = None,
                            allow_unpublished: bool = False) -> tuple[Path, dict, str]:
    card_path = payload.get("path")
    if not isinstance(card_path, str):
        raise ValueError("缺少知识卡片路径")
    posix = PurePosixPath(card_path)
    if len(posix.parts) != 2 or posix.parts[0] not in CATEGORIES or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*\.md", posix.parts[1]):
        raise ValueError("只允许删除分类目录根层的正式知识卡片")
    target = inside(ROOT, card_path)
    if target.parent.parent.resolve() != ROOT.resolve() or not target.is_file():
        raise ValueError("知识卡片不存在或路径无效")
    meta, body = document(target)
    if meta.get("record_kind") != "knowledge_card" or (expected_card_id and meta.get('card_id') != expected_card_id):
        raise ValueError("删除请求的稳定卡片身份与当前文件不匹配")
    if not allow_unpublished and (meta.get("status") != "processed" or meta.get("graph_include") is not True):
        raise ValueError("该文件不是当前已入库的正式知识卡片，不能从阅览页删除")
    actual_digest = digest(target.read_bytes())
    if payload.get("sha256") != actual_digest:
        if reference_cleanup_allows_hash_refresh(card_path, payload.get("sha256"), actual_digest):
            payload["sha256"] = actual_digest
        else:
            raise ValueError("\u9875\u9762\u4e2d\u7684\u5361\u7247\u7248\u672c\u5df2\u8fc7\u671f\uff0c\u8bf7\u5237\u65b0\u540e\u518d\u5220\u9664")
    title = title_from(body, target)
    return target, meta, title


def card_provenance_items(card_path: str, meta: dict, body: str) -> tuple[list[dict], list[str]]:
    """Return exclusive local capture/archive paths that can move with a card."""
    # Peer tombstones hide cards immediately, but their not-yet-moved files still share sources.
    known_cards = cards(ROOT, include_blocked=True)
    other_cards = [card for card in known_cards if card["path"] != card_path]
    shared_manifests = {
        str(manifest)
        for card in other_cards
        for manifest in (card.get("metadata", {}).get("archive_manifests", []) or [])
        if isinstance(manifest, str)
    }
    shared_capture_records = set()
    referenced_status_ids = set()
    for card in other_cards:
        for match in re.finditer(r"(?mi)^\s*-\s*Capture record:\s*`?([^`\r\n]+?)`?\s*$", card["text"]):
            shared_capture_records.add(match.group(1).strip())
        urls = list(card.get("metadata", {}).get("discovery_urls", []) or [])
        urls.extend(re.findall(r"https?://(?:www\.)?(?:x|twitter)\.com/[^\s)>]+", card["text"], re.I))
        for url in urls:
            status = re.search(r"/status/(\d+)", str(url))
            if status:
                referenced_status_ids.add(status.group(1))

    items: dict[str, dict] = {}
    skipped: list[str] = []

    def add_path(raw: str, kind: str, *, allow_directory: bool = False) -> None:
        try:
            lexical = ROOT
            for part in PurePosixPath(raw).parts:
                lexical = lexical / part
                if lexical.is_symlink():
                    skipped.append(str(raw) + "（路径包含符号链接）")
                    return
            target = inside(ROOT, raw)
            rel = relative(ROOT, target)
            if not target.exists() or target == ROOT or not (target.is_file() or (allow_directory and target.is_dir())):
                return
            items[rel] = {"source_path": rel, "kind": kind, "is_directory": target.is_dir()}
        except (OSError, ValueError):
            skipped.append(str(raw) + "（路径无效）")

    for match in re.finditer(r"(?mi)^\s*-\s*Capture record:\s*`?([^`\r\n]+?)`?\s*$", body):
        raw = match.group(1).strip()
        if raw in shared_capture_records:
            skipped.append(raw + "（仍被其他卡片引用）")
            continue
        path = PurePosixPath(raw)
        if len(path.parts) == 2 and path.parts[0] in CATEGORIES and path.suffix == ".md":
            add_path(raw, "capture_record")

    archive_manifests = meta.get("archive_manifests", []) or []
    if not isinstance(archive_manifests, list):
        archive_manifests = []
    for raw in archive_manifests:
        if not isinstance(raw, str):
            continue
        posix = PurePosixPath(raw)
        if len(posix.parts) < 4 or posix.parts[0:2] not in (("storage", "posts"), ("storage", "web"), ("storage", "repositories")) or posix.name != "manifest.json":
            skipped.append(raw + "（不属于受支持的归档清理路径）")
            continue
        if raw in shared_manifests:
            skipped.append(raw + "（仍被其他卡片引用）")
            continue
        try:
            manifest_path = inside(ROOT, raw)
            if not manifest_path.is_file():
                continue
            manifest_data = json.loads(manifest_path.read_text(encoding="utf-8"))
            folder = manifest_path.parent
            add_path(relative(ROOT, folder), "archive", allow_directory=True)
            comment = manifest_data.get("comment_context")
            if isinstance(comment, str):
                status_id = re.search(r"/status/(\d+)", str(manifest_data.get("url", "")))
                if status_id and status_id.group(1) in referenced_status_ids:
                    skipped.append(comment + "（该推文仍被其他卡片引用）")
                elif comment not in shared_manifests:
                    add_path(comment, "comment_context")
                else:
                    skipped.append(comment + "（仍被其他卡片引用）")
            # Repository mirrors contain reusable Git history. Move one only when no
            # other card references any version under the same repository archive.
            if posix.parts[1] == "repositories" and len(posix.parts) >= 7:
                repo_root = PurePosixPath(*posix.parts[:4])
                prefix = repo_root.as_posix() + "/"
                shared_repo = any(path.startswith(prefix) for path in shared_manifests)
                if not shared_repo:
                    add_path((repo_root / "mirror.git").as_posix(), "repository_mirror", allow_directory=True)
        except (OSError, ValueError, json.JSONDecodeError):
            skipped.append(raw + "（无法读取归档清单）")

    # If a parent directory is selected, avoid separately moving its descendants.
    selected = sorted(items, key=lambda value: (value.count("/"), value))
    compact = []
    for rel in selected:
        if any(rel.startswith(parent + "/") for parent in compact):
            continue
        compact.append(rel)
    return [items[rel] for rel in compact], skipped


def path_digest(path: Path) -> str:
    if path.is_file():
        return digest(path.read_bytes())
    rows = []
    for child in sorted(path.rglob("*")):
        if child.is_symlink():
            raise ValueError("归档目录含符号链接，无法安全纳入回收站")
        if child.is_file():
            rows.append((child.relative_to(path).as_posix(), digest(child.read_bytes())))
    return digest(json.dumps(rows, ensure_ascii=False, separators=(",", ":")))


def trash_manifest_path(operation_id: str) -> Path:
    if not isinstance(operation_id, str) or not re.fullmatch(r"[a-f0-9]{32}", operation_id):
        raise ValueError("无效的回收站条目 ID")
    matches = []
    for manifest_path in TRASH.glob("*/deletion.json"):
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if manifest.get("id") == operation_id and manifest.get("status") == "completed":
            matches.append(manifest_path)
    if len(matches) != 1:
        raise ValueError("回收站条目不存在或状态不可清理")
    return matches[0]


def restore_manifest_path(operation_id: str) -> Path:
    if not isinstance(operation_id, str) or not re.fullmatch(r"[a-f0-9]{32}", operation_id):
        raise ValueError("无效的回收站条目 ID")
    matches = []
    for manifest_path in TRASH.glob("*/deletion.json"):
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if manifest.get("id") == operation_id and manifest.get("status") in ("completed", "restoring", "recovery_required"):
            matches.append(manifest_path)
    if len(matches) != 1:
        raise ValueError("回收站条目不存在或不可恢复")
    manifest_path = matches[0]
    if manifest_path.is_symlink() or manifest_path.parent.is_symlink() or manifest_path.parent.parent.resolve() != TRASH.resolve():
        raise ValueError("回收站条目路径无效")
    return manifest_path


def list_trash_entries() -> list[dict]:
    entries = []
    if not TRASH.exists():
        return entries
    for manifest_path in TRASH.glob("*/deletion.json"):
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            status = manifest.get("status")
            if status not in ("completed", "restoring", "recovery_required") or manifest.get("id") is None:
                continue
            card_in_trash = inside(ROOT, manifest.get("trash_path", ""))
            source_path = manifest.get("source_path", "")
            card_at_source = inside(ROOT, source_path)
            if status == "completed" and not card_in_trash.is_file():
                continue
            if status in ("restoring", "recovery_required") and not (card_in_trash.is_file() or card_at_source.is_file()):
                location = "missing"
            elif card_in_trash.is_file():
                location = "trash"
            else:
                location = "source"
            entries.append({
                "id": manifest["id"],
                "title": manifest.get("title", Path(source_path).stem),
                "source_path": source_path,
                "deleted_at": manifest.get("deleted_at"),
                "trash_path": manifest.get("trash_path"),
                "source_items": manifest.get("source_items", []),
                "shared_sources_retained": manifest.get("shared_sources_retained", []),
                "relationship_impact": manifest.get("relationship_impact", {}),
                "status": status,
                "location": location,
                "restore_error": manifest.get("restore_error"),
            })
        except (OSError, ValueError, json.JSONDecodeError):
            continue
    return sorted(entries, key=lambda entry: entry.get("deleted_at") or "", reverse=True)


def inactive_snapshots_with_cards(card_paths: set[str]) -> list[Path]:
    status = index_status(ROOT)
    active = status.get("active") or {}
    active_docs = active_documents(active)
    if (status.get("job") or {}).get("status") in ("queued", "processing"):
        raise RuntimeError("LightRAG 索引仍在切换，暂不能清理回收站")
    index_root = ROOT / "storage/lightrag/codex_index"
    active_generation = active.get("generation")
    if any(path in active_docs for path in card_paths):
        raise RuntimeError("活动 LightRAG 索引仍包含待清理卡片，已停止永久清理")
    if active_generation:
        active_path = inside(index_root, active_generation)
        if active_path.parent.resolve() != index_root.resolve() or active_path.is_symlink():
            raise ValueError("活动 LightRAG 快照路径无效")
        if contains_reference(active_path, card_paths):
            raise RuntimeError("活动 LightRAG 索引仍引用待清理卡片，已停止永久清理")
    matches = []
    if not index_root.exists():
        return matches
    for manifest_path in index_root.glob("*/manifest.json"):
        generation = manifest_path.parent
        if generation.name == active.get("generation"):
            continue
        if generation.parent.resolve() != index_root.resolve() or generation.is_symlink():
            continue
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        docs = {entry.get("path") for entry in manifest.get("documents", []) if isinstance(entry, dict)}
        if docs.intersection(card_paths) or contains_reference(generation, card_paths):
            matches.append(generation)
    return matches


def run_purge(jobs: dict, job_id: str, manifest_paths: list[Path] | None, lock_stream) -> None:
    purged = []
    try:
        if manifest_paths is None:
            manifest_paths = completed_trash_manifest_paths()
        if not manifest_paths:
            set_job(jobs, job_id, status="completed", message="回收站为空", purged=[], total=0)
            return
        card_paths = set()
        purge_items = []
        purge_records = []
        for manifest_path in manifest_paths:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            card_path = manifest.get("source_path", "")
            parsed = PurePosixPath(card_path)
            if len(parsed.parts) != 2 or parsed.parts[0] not in CATEGORIES or parsed.suffix != ".md":
                raise ValueError("回收站卡片路径无效，已停止永久清理")
            card_paths.add(parsed.as_posix())
            if manifest.get('status') != 'completed':
                raise ValueError('Only completed trash transactions may be purged')
            if not manifest.get('card_id'):
                old_meta, _ = document(inside(ROOT, manifest['trash_path']))
                manifest['card_id'] = old_meta.get('card_id')
            purge_event = state_manager.transaction_event(ROOT, jobs[job_id], manifest, 'purged')
            state_manager.validate_effect(ROOT, purge_event)
            purge_items.append({'event': purge_event, 'acknowledge': True,
                                'local_event': not jobs[job_id].get('sync_event_id')})
            purge_records.append({"id": manifest.get("id"), "status": "permanently_purged",
                                  "title": manifest.get("title"), "source_path": card_path,
                                  "source_items": manifest.get("source_items", []), "purged_at": now()})
        set_job(jobs, job_id, status="purging", message="正在核对活动索引和历史快照…")
        stale_snapshots = inactive_snapshots_with_cards(card_paths)
        reader_paths = []
        for old_manifest in (ROOT / 'storage/read-releases').glob('*/manifest.json'):
            old = json.loads(old_manifest.read_text(encoding='utf-8'))
            if any(d['path'] in card_paths for d in old.get('documents', [])):
                reader_paths.append(old_manifest.parent)
        audit_records = list(purge_records)
        if stale_snapshots:
            audit_records.append({"id": job_id, "status": "inactive_index_snapshots_purged",
                                  "card_paths": sorted(card_paths),
                                  "generations": [path.name for path in stale_snapshots], "at": now()})
        witness = {'items': purge_items, 'card_paths': sorted(card_paths),
                   'absent_paths': [relative(ROOT, path) for path in
                                    [*(p.parent for p in manifest_paths), *stale_snapshots, *reader_paths]],
                   'source_absent': sorted(card_paths), 'audit_records': audit_records,
                   'purged': purge_records,
                   'cleaned_snapshots': [path.name for path in stale_snapshots]}
        witness_path = ROOT / 'storage/runtime/state-purge-outbox' / (job_id + '.json')
        json_write(witness_path, witness)
        cleaned_reader_snapshots = purge_snapshots(ROOT, card_paths)
        set_job(jobs, job_id, status="purging", message=f"正在永久清理 {len(manifest_paths)} 个回收站条目")
        for manifest_path in manifest_paths:
            if not manifest_path.is_file():
                continue
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            if manifest.get("status") != "completed":
                continue
            operation_dir = inside(ROOT, manifest_path.parent)
            if operation_dir.parent.resolve() != TRASH.resolve():
                raise ValueError("回收站条目路径无效")
            item = next(record for record in purge_records if record["id"] == manifest.get("id"))
            shutil.rmtree(operation_dir)
            purged.append(item)
            set_job(jobs, job_id, status="purging", message=f"已清理 {len(purged)}/{len(manifest_paths)} 个条目",
                    purged=len(purged), total=len(manifest_paths))
        cleaned_snapshots = []
        for generation in stale_snapshots:
            if generation.exists() and generation.parent.resolve() == (ROOT / "storage/lightrag/codex_index").resolve():
                shutil.rmtree(generation)
                cleaned_snapshots.append(generation.name)
        state_manager.recover_outbox(ROOT, append_audit_once)
        set_job(jobs, job_id, status="completed",
                message=f"已永久清理 {len(purged)} 个条目及相关旧索引/阅览快照",
                purged=purged, cleaned_snapshots=cleaned_snapshots,
                cleaned_reader_snapshots=cleaned_reader_snapshots,
                cleaned_index_snapshot_count=len(cleaned_snapshots),
                cleaned_reader_snapshot_count=len(cleaned_reader_snapshots), total=len(manifest_paths))
    except Exception as error:
        try:
            append_audit({"id": job_id, "status": "purge_failed", "error": str(error),
                          "purged": purged, "at": now()})
        except OSError:
            pass
        outbox = ROOT / 'storage/runtime/state-purge-outbox' / (job_id + '.json')
        retryable = bool(jobs[job_id].get('sync_event_id') and not outbox.exists())
        retry_after = retry_at_for_sync_job(jobs[job_id]) if retryable else None
        set_job(jobs, job_id, status="failed", message="回收站清理未完成", error=str(error),
                purged=purged, sync_retryable=retryable, sync_retry_after=retry_after)
    finally:
        try:
            lock_stream.close()
        finally:
            LOCK_PATH.unlink(missing_ok=True)


def expected_documents(root: Path) -> dict[str, str]:
    return {entry["path"]: entry["sha256"] for entry in curated_documents(root)}


def active_documents(manifest: dict) -> dict[str, str]:
    return {entry.get("path"): entry.get("sha256") for entry in manifest.get("documents", [])}


def reconcile_restored_index(timeout: float = 1800) -> dict:
    """Ensure a request with an ambiguous network result cannot leave a stale corpus active."""
    expected = expected_documents(ROOT)
    deadline = time.monotonic() + timeout
    consecutive_errors = 0
    while time.monotonic() < deadline:
        try:
            current = index_status(ROOT)
            consecutive_errors = 0
        except Exception:
            consecutive_errors += 1
            if consecutive_errors >= 30:
                raise RuntimeError("卡片已恢复，但无法确认 LightRAG 状态；请重新提交完整语料")
            time.sleep(2)
            continue
        active = current.get("active") or {}
        job = current.get("job") or {}
        if job.get("status") not in ("queued", "processing") and active_documents(active) == expected:
            return current
        if job.get("status") in ("queued", "processing"):
            time.sleep(2)
            continue
        try:
            submission = sync(ROOT, True)
        except Exception:
            time.sleep(2)
            continue
        revision = submission.get("revision") or (submission.get("active") or {}).get("revision")
        if revision:
            return wait_for_index(ROOT, revision, expected, max(1, deadline - time.monotonic()))
        time.sleep(2)
    raise RuntimeError("卡片已恢复，但完整索引重建超时；请重新提交完整语料")


def safe_restore_path(raw: str) -> Path:
    if not isinstance(raw, str) or not raw or "\\" in raw or ":" in raw or any(ord(char) < 32 for char in raw):
        raise ValueError("恢复路径无效")
    parsed = PurePosixPath(raw)
    if parsed.is_absolute() or any(part in ("", ".", "..") for part in parsed.parts):
        raise ValueError("恢复路径必须是规范项目相对路径")
    current = ROOT
    for part in parsed.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError("恢复路径包含符号链接：" + raw)
    return inside(ROOT, parsed.as_posix())


def restore_items_for_manifest(manifest_path: Path, manifest: dict) -> list[dict]:
    operation_dir = manifest_path.parent
    if operation_dir.is_symlink() or operation_dir.parent.resolve() != TRASH.resolve():
        raise ValueError("回收站操作目录无效")
    card_rel = manifest.get("source_path", "")
    parsed = PurePosixPath(card_rel)
    if len(parsed.parts) != 2 or parsed.parts[0] not in CATEGORIES or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*\.md", parsed.parts[1]):
        raise ValueError("回收站卡片原路径无效")
    safe_restore_path(card_rel)
    card_trash = safe_restore_path(manifest.get("trash_path", ""))
    expected_card_trash = operation_dir / parsed.as_posix()
    if card_trash != expected_card_trash.resolve():
        raise ValueError("回收站卡片位置与清单不一致")
    if not isinstance(manifest.get("sha256"), str) or not re.fullmatch(r"[a-f0-9]{64}", manifest["sha256"]):
        raise ValueError("回收站卡片校验值无效")
    if manifest_path.is_symlink():
        raise ValueError("回收站清单不能是符号链接")
    raw_items = manifest.get("source_items", [])
    if not isinstance(raw_items, list):
        raise ValueError("回收站来源清单无效")
    items = [{
        "source_path": parsed.as_posix(),
        "trash_path": relative(ROOT, card_trash),
        "kind": "knowledge_card",
        "is_directory": False,
        "sha256": manifest.get("sha256"),
    }]
    seen = {parsed.as_posix()}
    for raw in raw_items:
        if not isinstance(raw, dict) or not isinstance(raw.get("source_path"), str) or not isinstance(raw.get("trash_path"), str):
            raise ValueError("回收站来源清单项无效")
        source_rel = PurePosixPath(raw["source_path"])
        if source_rel.is_absolute() or not source_rel.parts or any(part in ("", ".", "..") for part in source_rel.parts):
            raise ValueError("来源原路径无效")
        source_name = source_rel.as_posix()
        if "\\" in raw["source_path"] or source_name != raw["source_path"]:
            raise ValueError("来源原路径必须使用规范相对路径")
        if source_name in seen or any(source_name.startswith(name + "/") or name.startswith(source_name + "/") for name in seen):
            raise ValueError("来源清单包含重复或重叠路径")
        seen.add(source_name)
        if not isinstance(raw.get("is_directory"), bool):
            raise ValueError("来源类型标记无效")
        kind = raw.get("kind")
        parts = source_rel.parts
        if kind == "capture_record":
            safe_kind_path = len(parts) == 2 and parts[0] in CATEGORIES and source_rel.suffix == ".md" and not raw["is_directory"]
        elif kind == "comment_context":
            safe_kind_path = source_name.startswith("storage/posts/") and source_name.endswith("/comment-context.md") and not raw["is_directory"]
        elif kind == "archive":
            safe_kind_path = len(parts) >= 4 and parts[0] == "storage" and parts[1] in ("posts", "web", "repositories") and raw["is_directory"]
        elif kind == "repository_mirror":
            safe_kind_path = len(parts) >= 5 and parts[:2] == ("storage", "repositories") and parts[-1] == "mirror.git" and raw["is_directory"]
        elif kind == "viewer_snapshot":
            safe_kind_path = len(parts) == 2 and parts[0] == ".playwright-mcp" and parts[1].startswith("page-") and source_rel.suffix in (".yml", ".png") and not raw["is_directory"]
        else:
            safe_kind_path = False
        if not safe_kind_path:
            raise ValueError("来源类型与原路径不匹配")
        source_sha = raw.get("sha256")
        if source_sha is not None and (not isinstance(source_sha, str) or not re.fullmatch(r"[a-f0-9]{64}", source_sha)):
            raise ValueError("来源校验值无效")
        if source_sha is None and kind != "repository_mirror":
            raise ValueError("此来源缺少校验值")
        source = safe_restore_path(source_name)
        trashed = safe_restore_path(raw["trash_path"])
        expected_trash = (operation_dir / "_sources" / source_name).resolve()
        if trashed != expected_trash:
            raise ValueError("来源回收位置与清单不一致")
        items.append({
            "source_path": source_name,
            "trash_path": relative(ROOT, trashed),
            "kind": raw.get("kind", "source"),
            "is_directory": raw["is_directory"],
            "sha256": raw.get("sha256"),
        })
    # The integrity digests are recorded before the first move. This lets a later
    # request safely resume a transaction interrupted between source moves.
    restore_hashes = manifest.get("restore_hashes", {})
    if not isinstance(restore_hashes, dict):
        raise ValueError("恢复完整性清单无效")
    for item in items:
        source = inside(ROOT, item["source_path"])
        trashed = inside(ROOT, item["trash_path"])
        item["source"] = source
        item["trashed"] = trashed
        item["restore_sha256"] = item["sha256"] or restore_hashes.get(item["source_path"])
    return items


def verify_restore_item(path: Path, item: dict) -> None:
    if path.is_symlink() or not path.exists():
        raise ValueError("恢复内容缺失或是符号链接：" + item["source_path"])
    if item["is_directory"] != path.is_dir():
        raise ValueError("恢复内容类型不一致：" + item["source_path"])
    if not item["is_directory"] and not path.is_file():
        raise ValueError("恢复文件无效：" + item["source_path"])
    actual = path_digest(path)
    expected = item.get("restore_sha256")
    if expected and actual != expected:
        raise ValueError("恢复内容校验失败：" + item["source_path"])
    item["restore_sha256"] = actual


def run_restore(jobs: dict, job_id: str, manifest_path: Path, lock_stream) -> None:
    manifest = None
    items = []
    references_restored = False
    restore_started = False
    committed = False
    materializing_token = None
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if not isinstance(manifest, dict):
            raise ValueError("回收站清单格式无效")
        if manifest.get("status") not in ("completed", "restoring", "recovery_required"):
            raise ValueError("回收站条目当前状态不可恢复")
        items = restore_items_for_manifest(manifest_path, manifest)
        prior_status = manifest["status"]
        restore_hashes = dict(manifest.get("restore_hashes", {}))
        for item in items:
            source_exists = item["source"].exists()
            trash_exists = item["trashed"].exists()
            if source_exists and trash_exists:
                raise ValueError("原位置和回收站同时存在同名内容，已停止恢复：" + item["source_path"])
            if not source_exists and not trash_exists:
                raise ValueError("原位置和回收站都找不到恢复内容：" + item["source_path"])
            if prior_status == "completed" and source_exists:
                raise ValueError("原位置已有文件或目录，未覆盖：" + item["source_path"])
            selected = item["source"] if source_exists else item["trashed"]
            verify_restore_item(selected, item)
            restore_hashes[item["source_path"]] = item["restore_sha256"]
        manifest['state_event'] = state_manager.transaction_event(ROOT, jobs[job_id], manifest, 'active')
        state_manager.validate_effect(ROOT, manifest['state_event'])
        manifest['state_acknowledge'] = True
        materializing_token = state_manager.MATERIALIZING.set(frozenset([manifest['card_id']]))
        manifest.update({"status": "restoring", "restore_hashes": restore_hashes,
                         "restore_started_at": manifest.get("restore_started_at") or now(),
                         "restore_error": None})
        json_write(manifest_path, manifest)
        restore_started = True
        set_job(jobs, job_id, status="restoring", title=manifest.get("title"),
                path=manifest.get("source_path"), message="正在恢复卡片和关联来源…")
        for item in items:
            if item["source"].exists():
                continue
            item["source"].parent.mkdir(parents=True, exist_ok=True)
            os.replace(item["trashed"], item["source"])
            set_job(jobs, job_id, status="restoring",
                    message="正在恢复卡片和来源：" + item["source_path"])
        card_meta, _ = document(items[0]["source"])
        if card_meta.get("record_kind") != "knowledge_card" or card_meta.get("status") != "processed" or card_meta.get("graph_include") is not True:
            raise ValueError("恢复目标不是可入库的正式知识卡片")
        restore_card_references(ROOT, manifest.get("reference_cleanup", []))
        references_restored = bool(manifest.get("reference_cleanup"))
        graph_result = export_graph(ROOT)
        expected = expected_documents(ROOT)
        set_job(jobs, job_id, status="indexing",
                message="本地图谱已重建，正在将恢复后的完整卡片集同步到 LightRAG",
                graph=graph_result)
        submission = sync(ROOT, True)
        revision = submission.get("revision") or (submission.get("active") or {}).get("revision")
        if not revision:
            raise RuntimeError("LightRAG 未返回新索引 revision")
        wait_for_index(ROOT, revision, expected)
        if expected_documents(ROOT) != expected:
            raise RuntimeError("索引构建期间卡片内容发生变化")
        state_manager.validate_effect(ROOT, manifest['state_event'])
        manifest['state_event'] = state_manager.finalize_event(jobs[job_id], manifest['state_event'])
        manifest.update({"status": "restored", "restored_at": now(),
                         "restore_revision": revision, "restore_error": None})
        json_write(manifest_path, manifest)
        committed = True
        state_manager.commit_transaction(ROOT, jobs[job_id], manifest['state_event'])
        if not jobs[job_id].get('sync_event_id'):
            state_manager.observe_release(ROOT, revision, expected)
        event = {"id": job_id, "operation": "restore", "status": "completed",
                 "trash_id": manifest.get("id"), "title": manifest.get("title"),
                 "source_path": manifest.get("source_path"),
                 "source_items": manifest.get("source_items", []),
                 "revision": revision, "restored_at": manifest["restored_at"]}
        try:
            append_audit(event)
        except OSError:
            pass
        set_job(jobs, job_id, status="completed",
                message="恢复完成：卡片、来源、本地图谱和 LightRAG 索引已一致更新",
                revision=revision, graph=graph_result, path=manifest.get("source_path"))
    except Exception as error:
        recovery_complete = not restore_started
        if restore_started and manifest is not None and items and not committed:
            rollback_errors = []
            if references_restored:
                try:
                    prune_card_references(ROOT, manifest["source_path"])
                except Exception as reference_error:
                    rollback_errors.append("关联行回滚失败：" + str(reference_error))
            if not rollback_errors:
                for item in reversed(items):
                    source = item["source"]
                    trashed = item["trashed"]
                    try:
                        if source.exists():
                            if trashed.exists():
                                raise RuntimeError("回收站和原位置同时存在内容：" + item["source_path"])
                            verify_restore_item(source, item)
                            trashed.parent.mkdir(parents=True, exist_ok=True)
                            os.replace(source, trashed)
                    except Exception as rollback_error:
                        rollback_errors.append(str(rollback_error))
            try:
                export_graph(ROOT)
            except Exception as graph_error:
                rollback_errors.append("本地图谱重建失败：" + str(graph_error))
            set_job(jobs, job_id, status="rolling_back",
                    message="正在核对回滚后的本地图谱与完整索引")
            try:
                reconcile_restored_index()
            except Exception as index_error:
                rollback_errors.append("LightRAG 对账失败：" + str(index_error))
            recovery_complete = not rollback_errors
            if rollback_errors:
                error = RuntimeError(str(error) + "；" + "；".join(rollback_errors))
        if committed:
            final_status = "restored"
        elif recovery_complete and restore_started:
            final_status = "completed"
        elif manifest is not None:
            final_status = manifest.get("status", "completed")
        else:
            final_status = "completed"
        if manifest is not None:
            manifest.update({"status": final_status, "restore_error": str(error),
                             "restore_failed_at": now()})
            try:
                json_write(manifest_path, manifest)
            except OSError:
                pass
        try:
            append_audit({"id": job_id, "operation": "restore",
                          "status": "failed" if recovery_complete else "recovery_required",
                          "trash_id": (manifest or {}).get("id"),
                          "source_path": (manifest or {}).get("source_path"),
                          "error": str(error), "at": now()})
        except OSError:
            pass
        if committed:
            set_job(jobs, job_id, status="completed",
                    message="恢复已完成；审计日志写入遇到问题", error=str(error))
        else:
            retryable = bool(restore_started and recovery_complete and not committed and
                             jobs[job_id].get("sync_event_id"))
            retry_after = retry_at_for_sync_job(jobs[job_id]) if retryable else None
            set_job(jobs, job_id, status="failed" if recovery_complete else "recovery_required",
                    message="恢复未完成；" + ("条目已回到回收站，图谱与索引已核对" if recovery_complete else "自动回滚未完成，请检查条目状态"),
                    error=str(error), path=(manifest or {}).get("source_path"),
                    sync_retryable=retryable, sync_retry_after=retry_after)
    finally:
        if materializing_token is not None:
            state_manager.MATERIALIZING.reset(materializing_token)
        try:
            lock_stream.close()
        finally:
            LOCK_PATH.unlink(missing_ok=True)


def run_delete(jobs: dict, job_id: str, payload: dict, lock_stream) -> None:
    source = None
    trashed = None
    moved = False
    moved_items: list[dict] = []
    reference_changes: list[dict] = []
    committed = False
    manifest_path = None
    manifest = None
    event = {"id": job_id, "started_at": now(), "path": payload.get("path")}
    try:
        sync_event_id = jobs[job_id].get('sync_event_id')
        event = state_store.load(ROOT).get(sync_event_id) if sync_event_id else None
        expected_card_id = event.get('object_id') if event else None
        source, meta, title = validate_delete_request(
            payload, expected_card_id=expected_card_id,
            allow_unpublished=bool(sync_event_id))
        _, body = document(source)
        source_rel = relative(ROOT, source)
        impact = relation_impact(ROOT, source_rel)
        provenance_items, skipped_items = card_provenance_items(source_rel, meta, body)
        provenance_items.extend(stale_page_snapshots(ROOT, source_rel, title))
        set_job(jobs, job_id, status="moving", title=title, path=source_rel,
                message=f"正在将知识卡片及 {len(provenance_items)} 项关联来源移入回收站", impact=impact)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        attempt = int(jobs[job_id].get("sync_attempt", 1))
        retry_suffix = f"-{attempt}" if jobs[job_id].get("sync_event_id") and attempt > 1 else ""
        operation_dir = TRASH / f"{stamp}-{job_id[:8]}{retry_suffix}"
        trashed = operation_dir / source_rel
        manifest_path = operation_dir / "deletion.json"
        operation_dir.mkdir(parents=True, exist_ok=False)
        card_sha = digest(source.read_bytes())
        if card_sha != payload.get("sha256"):
            raise ValueError("卡片在删除准备期间发生变化，请刷新后重试")
        manifest = {
            "id": job_id,
            "title": title,
            "card_id": meta.get("card_id"),
            "source_path": source_rel,
            "trash_path": relative(ROOT, trashed),
            "sha256": card_sha,
            "deleted_at": now(),
            "status": "pending",
            "relationship_impact": impact,
            "source_items": [],
            "shared_sources_retained": skipped_items,
            "reference_cleanup": [],
        }
        manifest['state_event'] = state_manager.transaction_event(ROOT, jobs[job_id], manifest, 'trashed')
        state_manager.validate_effect(ROOT, manifest['state_event'])
        manifest['state_acknowledge'] = not jobs[job_id].get('sync_event_id') or jobs[job_id].get('sync_target') == 'trashed'
        json_write(manifest_path, manifest)
        reference_changes = prune_card_references(ROOT, source_rel)
        manifest["reference_cleanup"] = reference_changes
        json_write(manifest_path, manifest)
        trashed.parent.mkdir(parents=True, exist_ok=True)
        moved_items.append({"source_path": source_rel, "trash_path": relative(ROOT, trashed),
                            "kind": "knowledge_card", "is_directory": False, "sha256": card_sha})
        os.replace(source, trashed)
        moved = True
        for item in provenance_items:
            original = inside(ROOT, item["source_path"])
            if not original.exists():
                continue
            if original.is_symlink():
                raise ValueError(f"来源路径是符号链接，已停止删除：{item['source_path']}")
            item_trash = operation_dir / "_sources" / item["source_path"]
            if item_trash.exists():
                raise ValueError(f"回收站目标路径已存在：{relative(ROOT, item_trash)}")
            item_digest = None if item["kind"] == "repository_mirror" else path_digest(original)
            item_trash.parent.mkdir(parents=True, exist_ok=True)
            moved_record = {**item, "trash_path": relative(ROOT, item_trash), "sha256": item_digest}
            moved_items.append(moved_record)
            os.replace(original, item_trash)
            manifest["source_items"].append(moved_record)
            json_write(manifest_path, manifest)

        graph_result = export_graph(ROOT)
        expected = expected_documents(ROOT)
        set_job(jobs, job_id, status="indexing", message="卡片与关联来源已移入回收站；本地图谱已更新，正在构建新索引",
                graph=graph_result, source_items=manifest["source_items"], shared_sources_retained=skipped_items)
        submission = sync(ROOT, True)
        revision = submission.get("revision") or (submission.get("active") or {}).get("revision")
        if not revision:
            raise RuntimeError("LightRAG 未返回新索引 revision，删除已回滚")
        status = wait_for_index(ROOT, revision, expected)
        if expected_documents(ROOT) != expected:
            raise RuntimeError("本地卡片在索引构建期间发生变化，删除已回滚并重新对账")
        state_manager.validate_effect(ROOT, manifest['state_event'])
        manifest['state_event'] = state_manager.finalize_event(jobs[job_id], manifest['state_event'])
        manifest.update({"status": "completed", "index_revision": revision, "completed_at": now()})
        json_write(manifest_path, manifest)
        committed = True
        state_manager.commit_transaction(ROOT, jobs[job_id], manifest['state_event'])
        if not jobs[job_id].get('sync_event_id'):
            state_manager.observe_release(ROOT, revision, expected)
        event.update({"status": "completed", "completed_at": now(), "impact": impact,
                      "trash_path": relative(ROOT, trashed), "source_items": manifest["source_items"],
                      "shared_sources_retained": skipped_items, "revision": revision})
        try:
            append_audit(event)
        except OSError:
            pass
        set_job(jobs, job_id, status="completed", message="删除完成：本地图谱与 LightRAG 索引已一致更新",
                impact=impact, graph=graph_result, revision=revision, trash_path=relative(ROOT, trashed),
                source_items=manifest["source_items"], shared_sources_retained=skipped_items,
                index_status=status.get("job", {}).get("status", "processed"))
    except Exception as error:
        recovery_complete = committed or (not moved and not reference_changes)
        if not committed and (moved or reference_changes):
            try:
                if moved:
                    for item in reversed(moved_items):
                        original = inside(ROOT, item["source_path"])
                        item_trash = inside(ROOT, item["trash_path"])
                        if item_trash.exists() and not original.exists():
                            original.parent.mkdir(parents=True, exist_ok=True)
                            os.replace(item_trash, original)
                    if source and source.exists():
                        moved = False
                if source and not source.exists():
                    raise RuntimeError("knowledge card was not restored")
                restore_card_references(ROOT, reference_changes)
                export_graph(ROOT)
                set_job(jobs, job_id, status="rolling_back", message="Card restored; reconciling the complete LightRAG corpus")
                reconcile_restored_index()
                recovery_complete = True
            except Exception as restore_error:
                error = RuntimeError(f"Delete failed: {error}; rollback or consistency check failed: {restore_error}")
            if not recovery_complete:
                error = RuntimeError(f"Delete failed: {error}; automatic recovery incomplete; inspect trash path: {relative(ROOT, trashed) if trashed else 'unknown'}")
        final_status = "completed" if committed else "rolled_back" if recovery_complete else "recovery_required"
        if manifest is not None and manifest_path is not None:
            manifest.update({"status": final_status, "error": str(error)})
            if final_status == "rolled_back":
                manifest["restored_at"] = now()
            try:
                json_write(manifest_path, manifest)
            except OSError:
                pass
        event.update({"status": final_status, "error": str(error)})
        event["completed_at" if committed else "failed_at"] = now()
        try:
            append_audit(event)
        except OSError:
            pass
        message = ("删除已完成；最终状态记录发生异常" if committed else
                   "删除未完成，知识卡片与索引已恢复" if recovery_complete else
                   "自动恢复未完成，请检查回收站清单")
        retryable = bool(not committed and recovery_complete and jobs[job_id].get("sync_event_id"))
        retry_after = retry_at_for_sync_job(jobs[job_id]) if retryable else None
        set_job(jobs, job_id, status="completed" if committed else "failed" if recovery_complete else "recovery_required",
                message=message,
                error=str(error), trash_path=relative(ROOT, trashed) if trashed else None,
                sync_retryable=retryable, sync_retry_after=retry_after)
    finally:
        try:
            lock_stream.close()
        finally:
            LOCK_PATH.unlink(missing_ok=True)


def archived_x_posts(card_relative: str):
    target = inside(ROOT, card_relative)
    if target.parent.parent.resolve() != ROOT.resolve() or target.parent.name not in CATEGORIES or target.suffix != ".md" or not target.is_file():
        raise ValueError("不支持的知识卡片路径")
    metadata, card_body = document(target)
    state_manager.assert_readable(ROOT, metadata.get('card_id'))
    if metadata.get("record_kind") != "knowledge_card" or metadata.get("status") != "processed" or metadata.get("graph_include") is not True:
        raise ValueError("原帖归档仅对已入库知识卡片开放")

    posts_root = inside(ROOT, "storage/posts")
    posts = []
    manifest_references = metadata.get("archive_manifests", [])
    if not isinstance(manifest_references, list):
        raise ValueError("Invalid archive manifest list")
    for manifest_relative in manifest_references:
        if not isinstance(manifest_relative, str):
            continue
        manifest_path = inside(ROOT, manifest_relative)
        if not manifest_path.is_relative_to(posts_root) or manifest_path.suffix != ".json" or not manifest_path.is_file():
            continue
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if not isinstance(manifest, dict) or manifest.get("kind") != "x" or manifest.get("complete") is not True:
            continue
        archive_root = manifest_path.parent.resolve()
        content_relative = manifest.get("content")
        if not isinstance(content_relative, str):
            continue
        content_path = inside(ROOT, content_relative)
        if not content_path.is_file() or not content_path.is_relative_to(archive_root):
            continue

        media_files = []
        media_entries = manifest.get("media", [])
        for item in (media_entries if isinstance(media_entries, list) else []):
            if not isinstance(item, dict) or not isinstance(item.get("path"), str):
                continue
            media_path = inside(ROOT, item["path"])
            if media_path.is_file() and media_path.is_relative_to(archive_root):
                media_files.append(media_path)
        source_path = inside(ROOT, archive_root / "source.json")
        source = json.loads(source_path.read_text(encoding="utf-8")) if source_path.is_file() and source_path.is_relative_to(archive_root) else {}
        if not isinstance(source, dict):
            source = {}
        posts.append({"content": content_path, "media": media_files, "source": source})

    if not posts:
        raise ValueError("这张知识卡片没有可查看的 X 原帖归档")
    title_match = re.search(r"(?m)^#\s+(.+)$", card_body)
    return (title_match.group(1).strip() if title_match else target.stem), posts


def archive_mime_type(path: Path) -> str:
    if path.suffix.lower() == ".webp":
        return "image/webp"
    return mimetypes.guess_type(path.name)[0] or "application/octet-stream"


def archive_page(card_relative: str, title: str, posts: list[dict]) -> bytes:
    card_url = quote(card_relative, safe="/")
    sections = []
    for archive_index, post in enumerate(posts):
        source = post["source"]
        author = html.escape(str(source.get("author") or "X 原帖"))
        published = html.escape(str(source.get("published") or ""))
        text = html.escape(post["content"].read_text(encoding="utf-8-sig"))
        media = []
        for media_index, media_path in enumerate(post["media"]):
            url = f"/archive/media/{card_url}/{archive_index}/{media_index}"
            label = html.escape(media_path.name)
            mime = archive_mime_type(media_path)
            if mime.startswith("image/"):
                media.append(f'<figure><a href="{url}" target="_blank" rel="noopener noreferrer"><img src="{url}" alt="{label}" loading="lazy"></a><figcaption>{label}</figcaption></figure>')
            elif mime.startswith("video/"):
                media.append(f'<figure><video src="{url}" controls preload="metadata"></video><figcaption>{label}</figcaption></figure>')
            else:
                media.append(f'<p><a href="{url}" download>{label}</a></p>')
        media_html = f'<div class="media-grid">{"".join(media)}</div>' if media else ""
        heading = f"{author} · {published}" if published else author
        sections.append(f"<section><h2>{heading}</h2><pre>{text}</pre>{media_html}</section>")

    escaped_title = html.escape(title)
    page = (
        '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{escaped_title} · 已下载原帖</title>'
        '<style>body{margin:0;background:#111820;color:#e5edf2;font:15px/1.6 system-ui,sans-serif}'
        'main{max-width:960px;margin:0 auto;padding:28px 20px}h1{font-size:22px}'
        'section{margin:18px 0;padding:20px;background:#1b2731;border:1px solid #344653;border-radius:12px}'
        'h2{font-size:15px;color:#b7dbe5}pre{white-space:pre-wrap;overflow-wrap:anywhere;'
        'font:14px/1.7 ui-monospace,monospace;color:#e2e9ed}'
        '.media-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-top:18px}'
        'figure{margin:0;padding:8px;background:#111820;border-radius:9px}img,video{display:block;width:100%;max-height:620px;object-fit:contain}'
        'figcaption{margin-top:6px;color:#9fb0bb;font-size:12px}a{color:#93deeb}</style>'
        f'</head><body><main><h1>{escaped_title} · 已下载原帖</h1>{"".join(sections)}</main></body></html>'
    )
    return page.encode("utf-8")


class ViewerHandler(BaseHTTPRequestHandler):
    server_version = "MyAIMemoryViewer/1.0"
    jobs: dict[str, dict] = {}

    def log_message(self, fmt, *args):
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))

    def send_json(self, status: int, value: dict) -> None:
        body = json.dumps(value, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def local_request(self) -> bool:
        if self.client_address[0] not in ("127.0.0.1", "::1"):
            return False
        host = self.headers.get("Host", "").lower()
        port = self.server.server_port
        if host not in (f"{HOST}:{port}", f"localhost:{port}"):
            return False
        origin = self.headers.get("Origin")
        return origin in (None, f"http://{HOST}:{port}", f"http://localhost:{port}")

    def authorized_request(self) -> bool:
        if self.local_request():
            return True
        if self.client_address[0] != "127.0.0.1":
            return False
        access = getattr(self.server, "serve_access", None)
        if not access:
            return False
        serve_host, allowed_users = access
        host = self.headers.get("Host", "").lower().rstrip(".")
        identity = self.headers.get("Tailscale-User-Login", "").strip().lower()
        origin = self.headers.get("Origin")
        origin_ok = origin == f"https://{serve_host}" or (self.command in ("GET", "HEAD") and origin is None)
        return (host in (serve_host, f"{serve_host}:443") and identity in allowed_users and origin_ok)

    def read_snapshot(self):
        try:
            return Snapshot(ROOT)
        except SnapshotUnavailable as error:
            self.send_json(503, {'error': str(error), 'status': 'reader_unavailable'})
            return None

    def send_source_file(self, target, source):
        media_type = mimetypes.guess_type(source['name'])[0] or 'application/octet-stream'
        if not (media_type.startswith(('image/', 'video/', 'audio/', 'text/')) or media_type == 'application/pdf'):
            media_type = 'application/octet-stream'
        if source['name'].lower().endswith(('.md', '.markdown')):
            media_type = 'text/markdown; charset=utf-8'
        self.send_response(200)
        self.send_header('Content-Type', media_type)
        self.send_header('Content-Length', str(source.get('size', target.stat().st_size)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Content-Security-Policy', "sandbox; default-src 'none'; style-src 'unsafe-inline'")
        self.end_headers()
        with target.open('rb') as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                self.wfile.write(chunk)

    def do_GET(self):
        if not self.authorized_request():
            self.send_error(403)
            return
        parsed = urlsplit(self.path)
        if parsed.path == '/api/v1/state':
            try:
                self.send_json(200, state_manager.overview(ROOT, consumer=True))
            except (ValueError, OSError, KeyError) as error:
                self.send_json(503, {'error': str(error)})
            return
        if parsed.path == '/api/v1/status':
            self.send_json(200, reader_status(ROOT))
            return
        if parsed.path == '/api/v1/reading-state':
            self.reading_state_request()
            return
        if parsed.path == '/api/v1/cards' or parsed.path.startswith('/api/v1/cards/') or parsed.path == '/api/v1/graph':
            snapshot = self.read_snapshot()
            if snapshot is None:
                return
            if parsed.path == '/api/v1/cards':
                params = parse_qs(parsed.query)
                query = params.get('q', [''])[0]
                category = params.get('category', [''])[0]
                try:
                    page, size = int(params.get('page', ['1'])[0]), int(params.get('page_size', ['20'])[0])
                except ValueError:
                    self.send_json(400, {'error': 'Invalid pagination'})
                    return
                if len(query) > 2000 or page < 1 or not 1 <= size <= 100:
                    self.send_json(400, {'error': 'Invalid pagination or query'})
                    return
                found = [card for card in snapshot.data['cards'] if
                         (not category or card['path'].split('/')[0] == category) and
                         query.casefold() in (card['text'] + card['path']).casefold()]
                self.send_json(200, {'snapshot_id': snapshot.id, 'total': len(found), 'page': page,
                                     'cards': found[(page - 1) * size:page * size]})
            elif parsed.path == '/api/v1/graph':
                self.send_json(200, {'snapshot_id': snapshot.id, 'nodes': snapshot.data['nodes'],
                                     'edges': snapshot.data['edges']})
            else:
                card_id = unquote(parsed.path[len('/api/v1/cards/'):])
                try:
                    self.send_json(200, {'snapshot_id': snapshot.id, 'card': snapshot.card(card_id)})
                except KeyError:
                    self.send_json(404, {'error': 'Not found'})
            return
        if parsed.path == "/api/health":
            self.send_json(200, {"status": "ready", "producer": True, "api_version": API_VERSION})
            return
        if parsed.path == "/api/delete-status":
            job_id = parse_qs(parsed.query).get("id", [""])[0]
            if not re.fullmatch(r"[a-f0-9]{32}", job_id):
                self.send_json(400, {"error": "无效的任务 ID"})
                return
            with JOB_LOCK:
                job = self.jobs.get(job_id)
            if job is None:
                job_file = JOBS / f"{job_id}.json"
                if job_file.exists():
                    try:
                        job = json.loads(job_file.read_text(encoding="utf-8"))
                    except (OSError, json.JSONDecodeError):
                        job = None
            if job is None:
                self.send_json(404, {"error": "任务不存在"})
            else:
                self.send_json(200, public_job(job))
            return
        if parsed.path == "/api/delete-queue":
            self.send_json(200, {"jobs": queue_snapshot(self.jobs)})
            return
        if parsed.path == "/api/trash":
            self.send_json(200, {"entries": list_trash_entries()})
            return
        if parsed.path in ("/", "/index.html"):
            self.send_json(404, {"error": "This local service processes producer transactions; use the reader on port 8763."})
            return
        if parsed.path.startswith('/archive/source/'):
            source_id = parsed.path[len('/archive/source/'):]
            if not re.fullmatch(r'[a-f0-9]{32}', source_id):
                self.send_json(404, {'error': 'Not found'})
                return
            try:
                source = source_catalog(cards(ROOT)).get(source_id)
                if not source:
                    self.send_json(404, {'error': 'Not found'})
                    return
                target = inside(ROOT, source['path'])
                if source.get('sha256') and file_sha256(target) != source['sha256']:
                    raise ValueError('Archived source checksum mismatch')
                self.send_source_file(target, source)
            except (ValueError, OSError, KeyError, TypeError) as error:
                self.send_json(404, {'error': str(error)})
            return
        if parsed.path.startswith('/api/v1/sources/'):
            source_id = parsed.path[len('/api/v1/sources/'):]
            if not re.fullmatch(r'[a-f0-9]{32}', source_id):
                self.send_json(404, {'error': 'Not found'})
                return
            snapshot = self.read_snapshot()
            if snapshot is None:
                return
            try:
                target, source = snapshot.source(source_id)
            except KeyError:
                self.send_json(404, {'error': 'Not found'})
                return
            self.send_source_file(target, source)
            return
        if parsed.path.startswith("/archive/media/"):
            raw = unquote(parsed.path[len("/archive/media/"):])
            try:
                card_relative, archive_index, media_index = raw.rsplit("/", 2)
                if not re.fullmatch(r"\d+", archive_index) or not re.fullmatch(r"\d+", media_index):
                    raise ValueError("Invalid media index")
                _, posts = archived_x_posts(card_relative)
                media_path = posts[int(archive_index)]["media"][int(media_index)]
                body = media_path.read_bytes()
            except (ValueError, OSError, json.JSONDecodeError, IndexError):
                self.send_error(404)
                return
            content_type = archive_mime_type(media_path)
            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(body)
            return
        if parsed.path.startswith("/archive/"):
            card_relative = unquote(parsed.path[len("/archive/"):])
            try:
                title, posts = archived_x_posts(card_relative)
                canonical_path = relative(ROOT, inside(ROOT, card_relative))
                body = archive_page(canonical_path, title, posts)
            except (ValueError, OSError, json.JSONDecodeError):
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy", "default-src 'none'; img-src 'self'; media-src 'self'; style-src 'unsafe-inline'")
            self.end_headers()
            self.wfile.write(body)
            return
        if parsed.path.startswith("/source/"):
            raw = unquote(parsed.path[len("/source/"):])
            try:
                target = inside(ROOT, raw)
                if target.parent.parent.resolve() != ROOT.resolve() or target.parent.name not in CATEGORIES or target.suffix != ".md" or not target.is_file():
                    raise ValueError("不支持的来源路径")
                meta, _ = document(target)
                if meta.get("record_kind") != "knowledge_card":
                    raise ValueError("来源不是正式知识卡片")
                state_manager.assert_readable(ROOT, meta.get('card_id'))
                body = target.read_bytes()
            except (ValueError, OSError):
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/markdown; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)
            return
        self.send_error(404)

    def reading_state_request(self):
        try:
            reading_state.http_request(self, ROOT, {c['id'] for c in cards(ROOT)}, self.send_json)
        except (ValueError, OSError):
            self.send_json(503, {'error': 'Card inventory unavailable'})

    def do_POST(self):
        if not self.authorized_request():
            self.send_error(403)
            return
        parsed = urlsplit(self.path)
        if parsed.path == '/api/v1/reading-state':
            self.reading_state_request()
            return
        if parsed.path == '/api/v1/search':
            if self.headers.get_content_type() != 'application/json':
                self.send_json(415, {'error': 'JSON required'})
                return
            try:
                length = int(self.headers.get('Content-Length', '0'))
                if not 0 < length <= 32768:
                    raise ValueError('Search body is empty or too large')
                payload = json.loads(self.rfile.read(length))
                if not isinstance(payload, dict) or set(payload) - {'query', 'high_level_keywords', 'low_level_keywords', 'top_k'}:
                    raise ValueError('Unsupported search fields')
                snapshot = self.read_snapshot()
                if snapshot is None:
                    return
                self.send_json(200, snapshot.search(**payload))
            except (ValueError, json.JSONDecodeError, UnicodeDecodeError) as error:
                self.send_json(400, {'error': str(error)})
            except (HTTPError, URLError, TimeoutError) as error:
                self.send_json(503, {'error': f'LightRAG unavailable: {error}'})
            return
        if parsed.path == "/api/shutdown":
            if not self.local_request():
                self.send_json(403, {"error": "Shutdown is available only from the local browser"})
                return
            self.send_json(200, {"status": "stopping"})
            threading.Thread(target=self.server.shutdown, daemon=True).start()
            return
        if parsed.path not in ("/api/delete-card", "/api/trash/purge", "/api/trash/restore"):
            self.send_error(404)
            return
        if self.headers.get_content_type() != "application/json":
            self.send_json(415, {"error": "请求必须使用 JSON"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 8192:
                raise ValueError("请求体为空或过大")
            payload = json.loads(self.rfile.read(length))
            if not isinstance(payload, dict):
                raise ValueError("请求格式无效")
            request_title = None
            if parsed.path == "/api/delete-card":
                _, _, request_title = validate_delete_request(payload)
                operation = "delete"
                manifest_paths = []
            elif parsed.path == "/api/trash/restore":
                operation = "restore"
                restore_manifest_path(payload.get("id", ""))
                manifest_paths = []
            else:
                operation = "purge"
                if payload.get("all") is True:
                    manifest_paths = None
                else:
                    manifest_paths = [trash_manifest_path(payload.get("id", ""))]
        except (ValueError, json.JSONDecodeError, UnicodeDecodeError) as error:
            self.send_json(400, {"error": str(error)})
            return
        if operation == "purge" and manifest_paths == []:
            self.send_json(200, {"status": "completed", "message": "回收站为空", "purged": [], "total": 0})
            return
        if operation == "purge" and manifest_paths is None and not completed_trash_manifest_paths():
            self.send_json(200, {"status": "completed", "message": "回收站为空", "purged": [], "total": 0})
            return
        job_id = secrets.token_hex(16)
        messages = {"delete": "已加入删除队列", "purge": "已加入优先清理队列",
                    "restore": "已加入写入队列"}
        queue_request = {"payload": payload}
        if operation == "purge":
            queue_request["all"] = manifest_paths is None
            queue_request["manifest_paths"] = None if manifest_paths is None else [
                relative(ROOT, path) for path in manifest_paths
            ]
        job = {"id": job_id, "status": "queued", "path": payload.get("path"),
               "title": request_title, "operation": operation, "message": messages[operation],
               "created_at": now(), "updated_at": now(), "queue_request": queue_request}
        try:
            persist_job(job)
        except OSError as error:
            self.send_json(500, {"error": f"无法记录任务：{error}"})
            return
        with JOB_LOCK:
            self.jobs[job_id] = job
        try:
            task = queue_task_from_job(job)
        except (ValueError, OSError) as error:
            failed = set_job(self.jobs, job_id, status="failed", message="队列任务准备失败", error=str(error))
            self.send_json(400, public_job(failed))
            return
        enqueue_task(task, self.jobs)
        self.send_json(202, public_job(job))


def retry_purge_outboxes():
    for witness_path in (ROOT / 'storage/runtime/state-purge-outbox').glob('*.json'):
        witness = json.loads(witness_path.read_text(encoding='utf-8'))
        if any(inside(ROOT, name).exists() for name in witness['source_absent']):
            continue
        try:
            with mutation(ROOT):
                paths = set(witness['card_paths'])
                inactive_snapshots_with_cards(paths)  # Includes the active-index exclusion check.
                purge_snapshots(ROOT, paths)
                for name in witness['absent_paths']:
                    target = inside(ROOT, name)
                    allowed = (target.parent.resolve() in {
                        TRASH.resolve(), (ROOT / 'storage/read-releases').resolve(),
                        (ROOT / 'storage/lightrag/codex_index').resolve()})
                    if not allowed or target.is_symlink():
                        raise ValueError('Unsafe purge retry target')
                    if target.exists():
                        shutil.rmtree(target)
                state_manager.recover_outbox(ROOT, append_audit_once)
        except FileExistsError:
            return


def synchronize_states(jobs):
    """Apply trusted peer lifecycle intents through the same local transaction queue."""
    if LOCK_PATH.exists():
        return
    retry_purge_outboxes()
    state_manager.recover_outbox(ROOT, append_audit_once)
    receipts = state_store.receipts(ROOT)
    with state_store.locked(ROOT):
        device_id = state_store.device(ROOT)['device_id']
    applied = receipts.get(device_id, {})
    for row in state_store.business(ROOT):
        if row['field'] == 'reading' and not row['sync_pending'] and row['event_id'] not in applied:
            state_store.acknowledge(ROOT, row['event_id'])
    for plan in state_manager.plan_lifecycle(ROOT):
        if plan['status'] == 'waiting':
            continue
        if plan['status'] == 'action':
            job_id = uuid.uuid5(uuid.NAMESPACE_URL, plan['event_id'] + ':' + plan['operation']).hex
            with JOB_LOCK:
                existing = dict(jobs.get(job_id) or {})
            if existing:
                legacy_failed = 'sync_retryable' not in existing and 'sync_attempt' not in existing
                if (existing.get('status') != 'failed' or
                        not (existing.get('sync_retryable') is True or legacy_failed) or
                        plan['operation'] not in ('delete', 'restore', 'purge') or
                        existing.get('sync_event_id') != plan['event_id']):
                    continue
                if plan['operation'] == 'purge' and (ROOT / 'storage/runtime/state-purge-outbox' / (job_id + '.json')).exists():
                    continue
                retry_after = existing.get('sync_retry_after')
                try:
                    if retry_after and datetime.fromisoformat(retry_after) > datetime.now(timezone.utc):
                        continue
                except (TypeError, ValueError):
                    pass
                task = queue_task_from_job(existing)
                set_job(jobs, job_id, status='queued', sync_attempt=int(existing.get('sync_attempt', 1)) + 1,
                        sync_retryable=False, sync_retry_after=None,
                        message='正在重试应用另一台设备的最新状态', error=None)
                enqueue_task(task, jobs)
                continue
            job = {'id': job_id, 'operation': plan['operation'], 'status': 'queued',
                   'path': plan['path'], 'created_at': now(), 'updated_at': now(),
                   'message': '正在应用另一台设备的最新状态', 'sync_event_id': plan['event_id'],
                   'sync_target': plan['target'], 'sync_attempt': 1, 'sync_retryable': False,
                   'queue_request': {'payload': plan['payload']}}
            if plan['operation'] == 'purge':
                job['queue_request']['manifest_paths'] = [relative(ROOT, trash_manifest_path(plan['payload']['id']))]
            persist_job(job)
            with JOB_LOCK:
                jobs[job_id] = job
            enqueue_task(queue_task_from_job(job), jobs)
            continue
        # Files already arrived via Git/previous work: verify the actual index before acknowledging.
        try:
            with mutation(ROOT):
                expected = expected_documents(ROOT)
                active = index_status(ROOT).get('active') or {}
                if active.get('status') != 'processed' or active_documents(active) != expected:
                    continue
                if plan['status'] == 'verify_purged':
                    if any(json.loads(p.read_text(encoding='utf-8')).get('card_id') == plan['card_id']
                           and json.loads(p.read_text(encoding='utf-8')).get('status') not in ('restored', 'rolled_back')
                           for p in TRASH.glob('*/deletion.json')):
                        continue
                    purge_snapshots(ROOT, {plan['path']})
                    for generation in inactive_snapshots_with_cards({plan['path']}):
                        shutil.rmtree(generation)
                    event = state_store.load(ROOT).get(plan['event_id'])
                    if event is None:
                        continue
                state_store.acknowledge(ROOT, plan['event_id'])
        except (FileExistsError, OSError, ValueError):
            continue


def state_sync_worker(jobs):
    while True:
        try:
            synchronize_states(jobs)
        except Exception as error:
            try:
                json_write(ROOT / 'storage/runtime/state-sync.json', {'checked_at': now(), 'error': str(error)})
            except OSError:
                pass
        time.sleep(5)


def main(port=PORT):
    server = ThreadingHTTPServer((HOST, port), ViewerHandler)
    server.serve_access = tailscale_access(ROOT)
    server.daemon_threads = False
    try:
        state_manager.initialize(ROOT)
        state_manager.recover_outbox(ROOT, append_audit_once)
        load_persisted_jobs(ViewerHandler.jobs)
        ensure_queue_worker(ViewerHandler.jobs)
        threading.Thread(target=state_sync_worker, args=(ViewerHandler.jobs,), daemon=True).start()
        print(f"Knowledge viewer listening on http://{HOST}:{port}", flush=True)
        server.serve_forever(poll_interval=0.5)
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description='Local producer transaction service')
    parser.add_argument('--port', type=int, default=PORT)
    main(parser.parse_args().port)
