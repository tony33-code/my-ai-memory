"""Explicitly reviewed Markdown is the only graph input."""
import base64
import json
import os
import re
import time
from pathlib import Path
from urllib.request import Request, urlopen

from .common import CATEGORIES, digest, document, inside, json_read, json_write, now, relative


def cards(root, include_blocked=False):
    from .state_manager import blocked_cards, MATERIALIZING
    blocked = blocked_cards(root)
    result = []
    ids = set()
    for category in CATEGORIES:
        for path in sorted((Path(root) / category).glob("*.md")):
            meta, body = document(path)
            if meta.get("record_kind") != "knowledge_card" or meta.get("status") != "processed" or meta.get("graph_include") is not True:
                continue
            card_id = meta.get("card_id")
            if not isinstance(card_id, str) or not re.fullmatch(r"[a-z0-9][a-z0-9._-]+", card_id):
                raise ValueError(f"卡片缺少稳定 card_id：{path}")
            if card_id in ids:
                raise ValueError("重复 card_id：" + card_id)
            if card_id in blocked and card_id not in MATERIALIZING.get() and not include_blocked:
                continue
            manifests = meta.get("archive_manifests", [])
            if not manifests:
                raise ValueError("正式卡片缺少实际内容归档：" + str(path))
            archived_posts = []
            for manifest_path in manifests:
                archived = json_read(inside(root, manifest_path))
                if archived.get("complete") is not True or archived.get("local_content_retained") is False:
                    raise ValueError("归档不完整，禁止入库：" + manifest_path)
                content = archived.get("mirror") if archived.get("kind") == "github" else archived.get("content")
                if not content or not inside(root, content).exists():
                    raise ValueError("归档实际内容丢失：" + manifest_path)
                if archived.get("kind") == "x":
                    archived_posts.append(manifest_path)
            ids.add(card_id)
            result.append({"id": card_id, "path": relative(root, path), "text": body,
                           "sha256": digest(path.read_bytes()), "metadata": meta,
                           "archived_posts": archived_posts})
    return result


def graph_data(documents):
    """Validate reviewed relationships without writing an export or starting services."""
    nodes, edges = {}, []
    for card in documents:
        match = re.search(r"```knowledge-graph\s*\n(.*?)\n```", card["text"], re.S)
        if not match:
            continue
        data = json.loads(match[1])
        local_ids = set()
        for node in data.get("nodes", []):
            if not all(isinstance(node.get(k), str) and node[k].strip() for k in ("id", "label", "type")):
                raise ValueError("图节点需要 id、label、type：" + card["path"])
            local_ids.add(node["id"])
            existing = nodes.setdefault(node["id"], {**node, "cards": []})
            if existing["type"] != node["type"]:
                raise ValueError("同名节点类型冲突：" + node["id"])
            if card["path"] not in existing["cards"]:
                existing["cards"].append(card["path"])
        for edge in data.get("edges", []):
            if edge.get("source") not in local_ids or edge.get("target") not in local_ids:
                raise ValueError("边的端点必须在本卡片声明：" + card["path"])
            if not edge.get("relation") or not edge.get("evidence") or edge.get("status") not in ("verified", "source_claim", "analysis"):
                raise ValueError("边需要 relation、evidence、status：" + card["path"])
            edges.append({**edge, "card": card["path"]})
    return {"generated": now(), "engine": "curated-markdown-preview", "cards": documents,
            "nodes": list(nodes.values()), "edges": edges}


def render_graph(data):
    template = (Path(__file__).parent / "viewer.html").read_text(encoding="utf-8")
    styles = (Path(__file__).parent / "viewer.css").read_text(encoding="utf-8")
    brand_image = (Path(__file__).parent / "brand-mark.png").read_bytes()
    image_uri = "data:image/png;base64," + base64.b64encode(brand_image).decode("ascii")
    brand_mark = f'<img src="{image_uri}" alt="" width="56" height="56">'
    # Keep the favicon vector-only; embedding the bitmap here duplicates megabytes in the page.
    favicon_svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">'
                   '<rect width="128" height="128" rx="28" fill="#0b1015"/>'
                   '<circle cx="64" cy="64" r="39" fill="none" stroke="#ff9d00" stroke-width="3"/>'
                   '<ellipse cx="64" cy="64" rx="47" ry="17" fill="none" stroke="#ffb52e" stroke-width="3" transform="rotate(-35 64 64)"/>'
                   '<ellipse cx="64" cy="64" rx="19" ry="47" fill="none" stroke="#ff7a00" stroke-width="2" opacity=".75" transform="rotate(25 64 64)"/>'
                   '<circle cx="64" cy="64" r="8" fill="#fff0b3"/>'
                   '<circle cx="24" cy="44" r="4" fill="#ffb52e"/>'
                   '<circle cx="100" cy="32" r="3" fill="#ff7a00"/>'
                   '</svg>')
    favicon = "data:image/svg+xml;base64," + base64.b64encode(favicon_svg.encode("utf-8")).decode("ascii")
    template = template.replace("__VIEWER_STYLES__", styles)
    template = template.replace("__BRAND_MARK__", brand_mark).replace("__FAVICON_DATA_URI__", favicon)
    return template.replace("__GRAPH_DATA__", json.dumps(data, ensure_ascii=False, default=str).replace("<", "\\u003c"))


def export_graph(root):
    data = graph_data(cards(root))
    folder = Path(root) / "storage/graph"
    json_write(folder / "graph.json", data)
    return {"cards": len(data["cards"]), "nodes": len(data["nodes"]),
            "edges": len(data["edges"])}


def api(path, body=None, method=None):
    # Local configuration is a simple dotenv file, never executable shell code.
    config = Path(__file__).resolve().parents[2] / "deploy/lightrag/.env"
    defaults = {}
    if config.exists():
        for line in config.read_text(encoding="utf-8-sig").splitlines():
            if line.strip() and not line.lstrip().startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                defaults[key.strip()] = value.strip().strip("\"'")
    endpoint = os.environ.get("LIGHTRAG_URL", "http://127.0.0.1:9621").rstrip("/")
    headers = {"Content-Type": "application/json"}
    key = os.environ.get("LIGHTRAG_API_KEY", defaults.get("LIGHTRAG_API_KEY"))
    if key:
        headers["X-API-Key"] = key
    request = Request(endpoint + path, data=json.dumps(body).encode() if body is not None else None, headers=headers, method=method)
    with urlopen(request, timeout=900 if path == "/query" else 120) as response:
        return json.load(response)


def curated_documents(root):
    result = []
    for card in cards(root):
        text = card["text"]
        match = re.search(r"```knowledge-graph\s*\n(.*?)\n```", text, re.S)
        graph = json.loads(match[1]) if match else {"nodes": [], "edges": []}
        text = re.sub(r"```knowledge-graph\s*\n.*?\n```", "", text, flags=re.S).strip()
        result.append({"id": card["id"], "path": card["path"], "sha256": card["sha256"], "text": text, "graph": graph})
    return result


def sync(root, apply=False, wait=False, timeout=900):
    documents = curated_documents(root)
    if not apply:
        return {"status": "preview", "operation": "replace_curated_corpus_after_successful_build",
                "documents": [{"id": d["id"], "path": d["path"], "sha256": d["sha256"],
                               "nodes": len(d["graph"].get("nodes", [])), "edges": len(d["graph"].get("edges", []))} for d in documents],
                "generation_enabled": False}
    expected = {doc["path"]: doc["sha256"] for doc in documents}
    try:
        from .state_manager import local_index
        active = local_index(root).get("active") or {}
    except (OSError, ValueError):
        active = {}
    if not isinstance(active, dict):
        active = {}
    active_documents = active.get("documents")
    active_inventory = ({doc.get("path"): doc.get("sha256") for doc in active_documents}
                        if isinstance(active_documents, list)
                        and all(isinstance(doc, dict) for doc in active_documents) else {})
    if (active.get("status") == "processed" and active.get("revision")
            and isinstance(active_documents, list) and len(active_inventory) == len(active_documents)
            and active_inventory == expected):
        return {"revision": active["revision"], "status": "processed",
                "documents": len(active_documents), "entities": active.get("entities"),
                "relationships": active.get("relationships"), "generation_enabled": False,
                "unchanged": True}
    result = api("/memory/sync", {"documents": documents})
    json_write(Path(root) / "storage/lightrag/submission.json", result)
    if wait:
        revision = result.get("revision")
        if not revision:
            raise ValueError("LightRAG 未返回提交版本，不能确认索引完成")
        expected = {doc["path"]: doc["sha256"] for doc in documents}
        active = wait_for_index(root, revision, expected, timeout)["active"]
        from .state_manager import observe_release
        observe_release(root, revision, expected)
        return {"revision": revision, "status": "processed",
                "documents": len(active.get("documents", [])),
                "entities": active.get("entities"), "relationships": active.get("relationships"),
                "generation_enabled": False}
    return result


def index_status(root):
    return api("/memory/status")


def wait_for_index(root, revision, expected, timeout=1800):
    deadline = time.monotonic() + timeout
    consecutive_errors = 0
    while time.monotonic() < deadline:
        try:
            status = index_status(root)
            consecutive_errors = 0
        except Exception as error:
            consecutive_errors += 1
            if consecutive_errors >= 30:
                raise RuntimeError("LightRAG 状态连续不可用；请检查 memory.py status") from error
            time.sleep(2)
            continue
        active, job = status.get("active") or {}, status.get("job") or {}
        if active.get("revision") == revision and active.get("status") == "processed":
            if {doc["path"]: doc["sha256"] for doc in active.get("documents", [])} != expected:
                raise RuntimeError("索引 revision 已更新，但卡片版本清单与本地语料不一致")
            return status
        if job.get("revision") == revision and job.get("status") in ("failed", "interrupted"):
            raise ValueError("LightRAG 新索引构建失败，上一份索引已保留：" + str(job.get("error", job["status"])))
        time.sleep(2)
    raise RuntimeError("等待 LightRAG 新索引超时；请检查 memory.py status，后台任务可能仍在运行")


def retrieve(query, hl_keywords=None, ll_keywords=None, top_k=10, expected_revision=None):
    from .state_manager import blocked_cards
    root = Path(__file__).resolve().parents[2]
    active = index_status(root).get('active') or {}
    documents = active.get('documents', [])
    revision = expected_revision or active.get('revision')

    def has_blocked_document():
        blocked = blocked_cards(root)
        forbidden = {row['value']['path'] for row in blocked.values()}
        return any(doc.get('path') in forbidden for doc in documents)

    if has_blocked_document():
        raise ValueError('Lifecycle synchronization pending; rebuild the complete index before searching')
    payload = {"query": query, "hl_keywords": hl_keywords or [],
               "ll_keywords": ll_keywords or [], "top_k": top_k}
    if revision is not None:
        payload["expected_revision"] = revision
    result = api("/memory/search", payload)
    if revision is not None and result.get('revision') != revision:
        raise ValueError('LightRAG index changed during retrieval; retry the search')
    if has_blocked_document():
        raise ValueError('Lifecycle synchronization changed during retrieval; no results returned')
    return result
