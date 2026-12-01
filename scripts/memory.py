"""Run with .venv/Scripts/python scripts/memory.py --help."""
from __future__ import annotations

import argparse
import json
from contextlib import nullcontext
import re
import sys
import subprocess
from pathlib import Path, PurePosixPath

from aimemory.archive import archive_post, archive_repository, archive_web, compact_repositories, git
from aimemory.common import CATEGORIES, digest, document, inbox_items, inside, job_path, json_read, json_write, markdown, now, relative, repository, mutation, write
from aimemory.graph import api, cards, export_graph, sync, index_status, retrieve
from aimemory.xreader import read_x


def decision(root, args):
    folder, item, meta, url = job_path(root, args.item)
    targets = list(dict.fromkeys(repository(value) for value in args.repository))
    if args.kind in ("project", "mixed") and not targets:
        raise ValueError("项目分流必须给出已核实的 --repository")
    if args.kind not in ("project", "mixed") and targets:
        raise ValueError("该分流不接受仓库目标")
    if not args.evidence.strip():
        raise ValueError("必须记录实际阅读和分流依据")
    value = {"item": relative(root, item), "url": url, "kind": args.kind,
             "repositories": targets, "evidence": args.evidence, "decided": now(),
             "source_sha256": digest(item.read_bytes())}
    json_write(folder / "decision.json", value)
    from aimemory import state_manager
    capture = state_manager.observe_capture(root, item, url)
    state_manager.record_if_changed(root, 'capture', capture, 'routing', {
        'kind': args.kind, 'repositories': targets, 'source_sha256': value['source_sha256']})
    return value


def archive(root, args):
    folder, item, meta, url = job_path(root, args.item)
    plan = json_read(folder / "decision.json")
    if plan["source_sha256"] != digest(item.read_bytes()):
        raise ValueError("采集记录已更改，请重新分流核对")
    if plan["kind"] == "unresolved":
        return {"status": "inbox", "reason": plan["evidence"]}
    if plan["kind"] in ("post", "mixed") and not args.post_json:
        raise ValueError("X 正文归档需要 --post-json；先实际读取帖子并核对附件")
    results = []
    # Do not mutate Inbox status during archival; a failed download stays pending.
    for target in plan["repositories"]:
        results.append(archive_repository(root, target))
    if plan["kind"] in ("post", "mixed"):
        results.append(archive_post(root, url, args.post_json))
    if plan["kind"] == "web":
        results.append(archive_web(root, url, args.html_file))
    result = {"decision": plan, "archives": results, "complete": bool(results) and all(r["complete"] for r in results)}
    json_write(folder / "archive.json", result)
    from aimemory import state_manager
    for row in results:
        if row.get('manifest'):
            state_manager.observe_source(root, row['manifest'])
    return result


def finish(root, args):
    folder, item, meta, url = job_path(root, args.item)
    bundle = json_read(folder / "archive.json")
    if bundle["decision"]["source_sha256"] != digest(item.read_bytes()):
        raise ValueError("采集记录已更改，需重新核对归档")
    archive_manifests = [json_read(inside(root, archive["manifest"])) for archive in bundle["archives"]]
    if not bundle["complete"] or not all(
        manifest.get("complete") and manifest.get("local_content_retained") is not False
        for manifest in archive_manifests
    ):
        raise ValueError("实际内容归档尚不完整，保留 Inbox")
    card_path = inside(root, args.card)
    if card_path.parent.name not in CATEGORIES or card_path.parent.parent != Path(root):
        raise ValueError("正式卡片必须位于四个分类根目录之一")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*\.md", card_path.name):
        raise ValueError("卡片文件名必须使用小写 kebab-case")
    card_meta, body = document(card_path)
    targets = bundle["decision"]["repositories"]
    for existing in cards(root):
        if existing["path"] != relative(root, card_path) and set(existing["metadata"].get("repositories", [])) & set(targets):
            raise ValueError("同一仓库已有正式卡片，请更新：" + existing["path"])
    if url not in body:
        raise ValueError("卡片必须保留原始发现 URL")
    for target in bundle["decision"]["repositories"]:
        if target.lower() not in body.lower():
            raise ValueError("卡片缺少目标仓库 URL：" + target)
    if re.search(r"YYYY-MM-DD|OWNER/REPOSITORY|\bTODO\b", body):
        raise ValueError("请先完成卡片中的模板占位内容")
    destination = card_path.parent / item.name
    if destination.exists():
        raise ValueError("目标采集记录已存在：" + str(destination))
    if not args.reviewed:
        raise ValueError("请阅读归档正文、核实卡片和图关系后加 --reviewed")
    original_card = card_path.read_bytes()
    original_source = item.read_bytes()
    card_meta.update(record_kind="knowledge_card", card_id=card_meta.get("card_id", card_path.stem), status="processed", graph_include=True)
    manifests = list(dict.fromkeys(card_meta.get("archive_manifests", []) + [a["manifest"] for a in bundle["archives"]]))
    card_meta["archive_manifests"] = manifests
    card_meta["repositories"] = sorted(set(card_meta.get("repositories", []) + targets))
    card_meta["discovery_urls"] = list(dict.fromkeys(card_meta.get("discovery_urls", []) + [url]))
    capture_path = relative(root, destination)
    body = body.replace(relative(root, item), capture_path)
    if capture_path not in body:
        body += f"\n\n## Capture Provenance\n\n- `{capture_path}`\n"
    meta["status"] = "processed"
    from aimemory import state_manager
    meta.setdefault('capture_id', state_manager.capture_id(meta, item, url))
    _, source_body = document(item)
    try:
        write(card_path, markdown(card_meta, body))
        # Validate unique cards and graph before moving original evidence.
        export_graph(root)
        write(destination, markdown(meta, source_body))
        item.unlink()
    except Exception:
        write(card_path, original_card)
        write(item, original_source)
        if destination.exists():
            destination.unlink()
        export_graph(root)
        raise
    state_manager.observe_capture(root, destination, url)
    state_manager.observe_card(root, card_path)
    return {"card": relative(root, card_path), "capture": capture_path, "status": "processed"}


def _archive_ready(root, manifest_path):
    try:
        manifest = json_read(inside(root, manifest_path))
        if manifest.get("complete") is not True:
            return False
        if manifest.get("kind") == "github":
            mirror = inside(root, manifest.get("mirror", ""))
            commit = manifest.get("commit", "")
            if not mirror.is_dir() or not re.fullmatch(r"[0-9a-f]{40,64}", commit):
                return False
            git("--git-dir", mirror, "cat-file", "-e", commit + "^{commit}")
            git("--git-dir", mirror, "cat-file", "-e", commit + "^{tree}")
            return True
        content = manifest.get("content")
        return bool(content) and inside(root, content).is_file()
    except (OSError, ValueError, TypeError, subprocess.TimeoutExpired, json.JSONDecodeError):
        return False


def restore_archives(root, dry_run=False, progress=None):
    """Rebuild missing GitHub snapshots at the exact commits recorded by cards."""
    references = {}
    for category in CATEGORIES:
        for card_path in sorted((Path(root) / category).glob("*.md")):
            meta, _ = document(card_path)
            if (meta.get("record_kind") != "knowledge_card" or meta.get("status") != "processed"
                    or meta.get("graph_include") is not True):
                continue
            from aimemory.state_manager import blocked_cards
            if meta.get('card_id') in blocked_cards(root):
                continue
            for manifest_path in meta.get("archive_manifests", []):
                row = references.setdefault(str(manifest_path), {"cards": [], "metadata": meta})
                row["cards"].append(relative(root, card_path))

    tasks, blocked = [], []
    for manifest_path, row in sorted(references.items()):
        if _archive_ready(root, manifest_path):
            continue
        parts = PurePosixPath(manifest_path).parts
        if (len(parts) != 7 or parts[:2] != ("storage", "repositories")
                or parts[4] != "versions" or parts[6] != "manifest.json"
                or not re.fullmatch(r"[0-9a-f]{40,64}", parts[5])):
            blocked.append({"manifest": manifest_path, "cards": row["cards"], "reason": "非 GitHub 来源；需要原始归档备份"})
            continue

        expected_repo = "/".join(parts[2:4]).casefold()
        raw_repositories = row["metadata"].get("repositories", [])
        if isinstance(raw_repositories, str):
            raw_repositories = [raw_repositories]
        matching = []
        for candidate in raw_repositories:
            try:
                normalized = repository(candidate)
            except (TypeError, ValueError):
                continue
            if normalized.removeprefix("https://github.com/").casefold() == expected_repo:
                matching.append(normalized)
        if not matching:
            blocked.append({"manifest": manifest_path, "cards": row["cards"],
                            "reason": "卡片未提供与归档路径匹配的已核实仓库 URL"})
            continue
        tasks.append({"manifest": manifest_path, "url": matching[0], "commit": parts[5], "cards": row["cards"]})

    if dry_run:
        return {"ready": not tasks and not blocked, "planned": tasks, "blocked": blocked,
                "message": "计划按 depth=1 只下载卡片固定 commit 的 GitHub 代码树；X 和网页归档不会用新内容替代。"}

    restored, failures = [], []
    for task in tasks:
        if progress:
            progress({"event": "restore_start", **task})
        try:
            result = archive_repository(root, task["url"], task["commit"], prefer_shallow=True)
            expected = PurePosixPath(task["manifest"]).as_posix()
            if result.get("manifest") != expected:
                raise ValueError("归档工具返回路径与知识卡片记录不一致：" + str(result.get("manifest")))
            if result.get("complete") is not True or not _archive_ready(root, expected):
                raise ValueError("归档未通过完整性校验")
            restored.append(task)
            if progress:
                progress({"event": "restore_done", "manifest": expected, "complete": True})
        except Exception as error:
            failures.append({**task, "reason": str(error)})
            if progress:
                progress({"event": "restore_failed", "manifest": task["manifest"], "reason": str(error)})

    remaining = []
    for manifest_path, row in sorted(references.items()):
        if not _archive_ready(root, manifest_path):
            remaining.append({"manifest": manifest_path, "cards": row["cards"]})
    return {"ready": not remaining, "restored": restored, "failures": failures,
            "blocked": blocked, "remaining": remaining,
            "message": "GitHub 归档按卡片固定 commit 以 depth=1 恢复；X 和网页归档需从原始备份恢复。"}


def main():
    parser = argparse.ArgumentParser(description="Inbox → 实际内容 → 审阅 Markdown → 图谱；不会自动语义分流或推送 Git")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    sub = parser.add_subparsers(dest="command", required=True)
    state = sub.add_parser('state', help='统一状态：查看、发布本机内容元数据、导入/导出同步事件')
    state_sub = state.add_subparsers(dest='state_command', required=True)
    state_sub.add_parser('status')
    state_sub.add_parser('publish')
    state_export = state_sub.add_parser('export')
    state_export.add_argument('--output', type=Path, required=True)
    state_import = state_sub.add_parser('import')
    state_import.add_argument('--input', type=Path, required=True)
    reading = sub.add_parser('reading-state', help='导入/导出个人阅读状态，不修改卡片或索引')
    reading_sub = reading.add_subparsers(dest='reading_command', required=True)
    reading_sub.add_parser('status')
    reading_export = reading_sub.add_parser('export')
    reading_export.add_argument('--output', type=Path, required=True)
    reading_import = reading_sub.add_parser('import')
    reading_import.add_argument('--input', type=Path, required=True)
    reader = sub.add_parser('reader', help='准备并提供本机只读阅读快照')
    reader_sub = reader.add_subparsers(dest='reader_command', required=True)
    reader_sub.add_parser('prepare', help='显式装配本机只读快照，不远程发布或重建 LightRAG')
    reader_sub.add_parser('status', help='检查已准备的本机阅读快照')
    reader_start = reader_sub.add_parser('start', help='前台启动阅读网页和本机阅读 API，Ctrl+C 停止')
    reader_start.add_argument('--port', type=int, default=8763)
    sub.add_parser("inbox", help="阅读所有待处理记录，列出原文与候选仓库")
    notes = sub.add_parser('notes', help='处理阅览页已排队的详细笔记')
    notes_sub = notes.add_subparsers(dest='notes_command', required=True)
    notes_sub.add_parser('process', help='生成排队草稿并保留失败项')
    notes_sub.add_parser('migrate', help='将旧本机笔记复制到双机状态同步目录')
    p = sub.add_parser("read-x", help="调用 gallery-dl 读取原帖，输出供 Codex 审阅")
    p.add_argument("url")
    p.add_argument("--cookies", type=Path)
    p.add_argument("--output", type=Path)
    p = sub.add_parser("decide", help="记录 Codex 实际阅读后作出的分流")
    p.add_argument("--item", required=True)
    p.add_argument("--kind", choices=["project", "post", "mixed", "web", "unresolved"], required=True)
    p.add_argument("--repository", action="append", default=[])
    p.add_argument("--evidence", required=True)
    p = sub.add_parser("archive", help="执行已确认的内容归档")
    p.add_argument("--item", required=True)
    p.add_argument("--post-json", type=Path)
    p.add_argument("--html-file", type=Path)
    p = sub.add_parser("archive-repo", help="独立保存已有知识卡片对应仓库")
    p.add_argument("url")
    p = sub.add_parser("restore-archives", help="按卡片固定 commit 恢复缺失 GitHub 归档")
    p.add_argument("--dry-run", action="store_true", help="只列出可恢复的 GitHub 归档和阻塞项")
    p = sub.add_parser("compact-repos", help="按体积阈值移除超大 Git 镜像的历史")
    p.add_argument("--threshold-mb", type=float, default=100)
    p.add_argument("--remove-stale-snapshot-mirrors", action="store_true",
                   help="仅在源码 ZIP 校验通过时清理快照仓库旁残留的旧镜像")
    p = sub.add_parser("finish", help="审阅完成后发布卡片、移动原始采集记录")
    p.add_argument("--item", required=True)
    p.add_argument("--card", required=True)
    p.add_argument("--reviewed", action="store_true")
    sub.add_parser("graph", help="导出正式卡片和本地图谱数据")
    sub.add_parser("status", help="读取所有已提交卡片的 LightRAG 处理状态")
    sub.add_parser("health", help="检查 LightRAG 服务连接")
    p = sub.add_parser("sync", help="默认只预览 LightRAG 提交计划")
    p.add_argument("--apply", action="store_true")
    p.add_argument("--wait", action="store_true", help="等待提交版本成为 processed 活动索引")
    p.add_argument("--timeout", type=int, default=900, help="索引等待上限（秒）")
    p = sub.add_parser("query", help="只检索文档和图关系；最终答案由 Codex 生成")
    p.add_argument("question")
    p.add_argument("--high-keyword", action="append", default=[])
    p.add_argument("--low-keyword", action="append", default=[])
    args = parser.parse_args()
    if args.command == 'sync' and args.wait and not args.apply:
        parser.error('--wait requires --apply')
    if args.command == 'sync' and args.timeout <= 0:
        parser.error('--timeout must be positive')
    root = args.root.resolve()
    if args.command == 'notes':
        from aimemory.notes import migrate, process_pending
        try:
            if args.notes_command == 'migrate':
                print(json.dumps({'migrated': migrate(root)}))
                return 0
            result = process_pending(root)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 2 if result['pending'] else 0
        except (ValueError, OSError, TimeoutError) as error:
            print(str(error), file=sys.stderr)
            return 1
    if args.command == 'state':
        from aimemory import state_store, state_manager
        try:
            state_manager.initialize(root)
            state_manager.recover_outbox(root)
            if args.state_command == 'export':
                with args.output.open('x', encoding='utf-8') as stream:
                    json.dump(state_store.export_events(root, include_receipts=True), stream, ensure_ascii=False, indent=2)
                result = {'output': str(args.output.resolve())}
            elif args.state_command == 'import':
                result = state_store.import_events(root, json.loads(args.input.read_text(encoding='utf-8-sig')))
            elif args.state_command == 'publish':
                with mutation(root):
                    result = state_manager.publish_inventory(root)
            else:
                result = state_manager.overview(root)
            print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
            return 0
        except (ValueError, OSError, KeyError, TimeoutError) as error:
            print(str(error), file=sys.stderr)
            return 1
    if args.command == 'reading-state':
        from aimemory import reading_state
        try:
            if args.reading_command == 'export':
                result = reading_state.export_events(root)
                # Exclusive create avoids overwriting an earlier backup.
                with args.output.open('x', encoding='utf-8') as stream:
                    json.dump(result, stream, ensure_ascii=False)
                result = {'exported': len(result['events']), 'output': str(args.output.resolve())}
            elif args.reading_command == 'import':
                result = reading_state.import_events(root, json.loads(args.input.read_text(encoding='utf-8-sig')))
            else:
                from aimemory.graph import cards
                result = reading_state.get_states(root, [c['id'] for c in cards(root)])
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0
        except (ValueError, OSError, TimeoutError) as error:
            print(str(error), file=sys.stderr)
            return 1
    if args.command == 'reader':
        from aimemory import reader as reader_module
        try:
            if args.reader_command == 'start':
                from reader_server import main as start_reader
                start_reader(root, args.port)
                return 0
            result = reader_module.prepare(root) if args.reader_command == 'prepare' else reader_module.status(root)
            print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
            return 0 if result['status'] == 'ready' else 2
        except Exception as error:
            print(f'错误：{error}', file=sys.stderr)
            return 1
    mutating = args.command in ("decide", "archive", "archive-repo", "restore-archives", "compact-repos", "finish", "graph") or (args.command == "sync" and args.apply)
    try:
        with (mutation(root) if mutating else nullcontext()):
            if args.command == "inbox":
                result = inbox_items(root)
            elif args.command == "read-x":
                result = read_x(args.url, args.cookies)
                if args.output:
                    json_write(inside(root, args.output), result)
            elif args.command == "decide":
                result = decision(root, args)
            elif args.command == "archive":
                result = archive(root, args)
            elif args.command == "archive-repo":
                result = archive_repository(root, args.url)
            elif args.command == "restore-archives":
                result = restore_archives(root, args.dry_run,
                                          progress=lambda item: print(json.dumps(item, ensure_ascii=False), flush=True))
            elif args.command == "compact-repos":
                result = compact_repositories(root, args.threshold_mb, args.remove_stale_snapshot_mirrors,
                                              progress=lambda item: print(json.dumps(item, ensure_ascii=False), flush=True))
            elif args.command == "finish":
                result = finish(root, args)
            elif args.command == "graph":
                result = export_graph(root)
            elif args.command == "sync":
                result = sync(root, args.apply, wait=args.wait, timeout=args.timeout)
            elif args.command == "status":
                result = index_status(root)
            elif args.command == "health":
                result = api("/health")
            elif args.command == "query":
                result = retrieve(args.question, args.high_keyword, args.low_keyword)
            print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
            if args.command == "restore-archives" and not args.dry_run and not result["ready"]:
                return 2
    except Exception as error:
        print(f"错误：{error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
