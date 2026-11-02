"""LightRAG adapter: Codex supplies knowledge; only embeddings run locally.

Each corpus revision is built in a fresh directory. A failed custom-KG write
never replaces the active index. No OpenAI key or Codex login token is read.
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import os
import re
import secrets
from datetime import datetime, timezone
from pathlib import Path

import uvicorn
from fastapi import Depends, Header, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from lightrag import LightRAG, QueryParam
from lightrag.api import lightrag_server as upstream
from lightrag.api.config import global_args, initialize_config
from lightrag.utils import compute_mdhash_id

BASE = Path(os.environ.get("CODEX_INDEX_DIR", "/app/data/codex_index"))
BASE.mkdir(parents=True, exist_ok=True)
POINTER = BASE / "active.json"
JOB = BASE / "job.json"
lock = asyncio.Lock()
task = None
settings = {}
active_manifest = {}
proxies = []
ADAPTER_VERSION = 2


def save(path, value):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(temporary, path)


def load(path, default=None):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


async def no_generation(*args, **kwargs):
    raise RuntimeError("Generation disabled. Codex must supply graph data and query keywords, then compose the answer.")


class RagProxy:
    def __init__(self, target):
        self.target = target

    def __getattr__(self, name):
        return getattr(self.target, name)


def make_rag(**kwargs):
    global settings, active_manifest
    kwargs["llm_model_func"] = no_generation
    kwargs["role_llm_configs"] = {}
    kwargs["llm_model_name"] = "codex-external-no-generation"
    kwargs["rerank_model_func"] = None
    settings = dict(kwargs)
    active_manifest = load(POINTER, {})
    generation = active_manifest.get("generation", "empty")
    kwargs["working_dir"] = str(BASE / generation)
    kwargs["workspace"] = "codex_" + generation
    proxy = RagProxy(LightRAG(**kwargs))
    proxies.append(proxy)
    return proxy


def encode(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


class Corpus(BaseModel):
    documents: list[dict] = Field(max_length=1000)


class Retrieval(BaseModel):
    query: str = Field(min_length=1, max_length=2000)
    hl_keywords: list[str] = Field(default_factory=list, max_length=30)
    ll_keywords: list[str] = Field(default_factory=list, max_length=30)
    top_k: int = Field(default=10, ge=1, le=50)
    expected_revision: str | None = Field(default=None, pattern=r"^[a-f0-9]{64}$")


def payload_for(documents):
    """Merge reviewed relations deterministically, retaining all evidence."""
    chunks, entities, relationships, chunk_docs = [], {}, {}, {}
    full_docs, statuses = {}, {}
    timestamp = datetime.now(timezone.utc).isoformat()
    for doc in documents:
        card_id, path, text = doc["id"], doc["path"], doc["text"]
        if not re.fullmatch(r"[a-z0-9][a-z0-9._-]+", card_id):
            raise ValueError("Invalid card id")
        if not re.fullmatch(r"(?:robotics|llm|papers|tools)/[a-z0-9-]+\.md", path):
            raise ValueError("Invalid canonical card path")
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Empty document")
        doc_id = "doc-" + encode(path)[:32]
        source_name = card_id + ".md"
        full_docs[doc_id] = {"content": text, "file_path": path}

        def add_chunk(content, alias):
            # LightRAG strips surrounding whitespace from custom chunks before
            # persisting them. Normalize first so our expected chunk ID matches
            # the ID that `ainsert_custom_kg` stores (notably at newline edges).
            content = f"Canonical Markdown: {path}\n\n{content}".strip()
            chunks.append({"content": content, "source_id": alias, "file_path": source_name,
                           "chunk_order_index": len(chunks)})
            chunk_docs[compute_mdhash_id(content, prefix="chunk-")] = doc_id

        for offset in range(0, len(text), 1600):
            add_chunk(text[offset:offset + 1800], f"{card_id}:text:{offset}")
        graph = doc.get("graph", {"nodes": [], "edges": []})
        local_ids = set()
        for node in graph.get("nodes", []):
            node_id = node["id"]
            if not all(isinstance(node.get(k), str) and node[k].strip() for k in ("id", "label", "type")):
                raise ValueError("Nodes require id, label, type")
            local_ids.add(node_id)
            entry = entities.setdefault(node_id, {"node": node, "evidence": []})
            if entry["node"]["type"] != node["type"]:
                raise ValueError("Entity type conflict: " + node_id)
            entry["evidence"].append({"card": path, "source_name": source_name, "description": node.get("description", node["label"])})
        for edge in graph.get("edges", []):
            if edge.get("source") not in local_ids or edge.get("target") not in local_ids:
                raise ValueError("Missing relationship endpoint")
            if edge.get("status") not in ("verified", "source_claim", "analysis") or not edge.get("evidence") or not edge.get("relation"):
                raise ValueError("Relationships require evidence, relation and status")
            # LightRAG uses an undirected graph: retain every predicate in its description.
            key = tuple(sorted((edge["source"], edge["target"])))
            relationships.setdefault(key, []).append({**edge, "card": path, "source_name": source_name})
        statuses[doc_id] = {"status": "processed", "content_summary": text[:200],
                            "content_length": len(text), "file_path": path,
                            "created_at": timestamp, "updated_at": timestamp,
                            "track_id": "codex-curated", "chunks_count": 0,
                            "metadata": {"card_id": card_id, "producer": "codex"}}
    entity_list, relation_list = [], []
    for node_id, value in sorted(entities.items()):
        n = value["node"]
        evidence = value["evidence"]
        alias = "entity:" + encode(node_id)[:20]
        description = n["label"] + "\n" + json.dumps(evidence, ensure_ascii=False)
        path = evidence[0]["card"]
        content = "Entity: " + node_id + "\n" + description
        chunks.append({"content": content, "source_id": alias, "file_path": evidence[0]["source_name"]})
        chunk_docs[compute_mdhash_id(content, prefix="chunk-")] = "doc-" + encode(path)[:32]
        entity_list.append({"entity_name": node_id, "entity_type": n["type"], "description": description,
                            "source_id": alias, "file_path": evidence[0]["source_name"]})
    for endpoints, evidence in sorted(relationships.items()):
        alias = "relation:" + encode(endpoints)[:20]
        path = evidence[0]["card"]
        description = json.dumps(evidence, ensure_ascii=False)
        content = "Relationship evidence:\n" + description
        chunks.append({"content": content, "source_id": alias, "file_path": evidence[0]["source_name"]})
        chunk_docs[compute_mdhash_id(content, prefix="chunk-")] = "doc-" + encode(path)[:32]
        relation_list.append({"src_id": endpoints[0], "tgt_id": endpoints[1], "description": description,
                              "keywords": ", ".join(sorted({e["relation"] for e in evidence})),
                              "weight": 1.0, "source_id": alias, "file_path": evidence[0]["source_name"]})
    for doc_id in chunk_docs.values():
        statuses[doc_id]["chunks_count"] += 1
    return {"chunks": chunks, "entities": entity_list, "relationships": relation_list}, full_docs, statuses, chunk_docs


async def rebuild(documents, generation):
    global active_manifest
    candidate = None
    try:
        # An interrupted directory is never reused. Every attempt has a separate workspace.
        attempt = generation + "-" + secrets.token_hex(4)
        folder = BASE / attempt
        kwargs = {**settings, "working_dir": str(folder), "workspace": "codex_" + attempt}
        candidate = LightRAG(**kwargs)
        await candidate.initialize_storages()
        kg, full_docs, statuses, chunk_docs = payload_for(documents)
        save(JOB, {"status": "processing", "revision": generation, "attempt": attempt})
        has_content = any(kg.values()) or bool(full_docs) or bool(statuses)
        if any(kg.values()):
            await candidate.ainsert_custom_kg(kg)
        if full_docs:
            await candidate.full_docs.upsert(full_docs)
        # Correct the custom-KG source aliases to canonical per-document identities.
        for chunk_id, doc_id in chunk_docs.items():
            chunk = await candidate.text_chunks.get_by_id(chunk_id)
            if chunk is None:
                raise RuntimeError("Missing persisted chunk: " + chunk_id)
            await candidate.text_chunks.upsert({chunk_id: {**chunk, "full_doc_id": doc_id}})
        if statuses:
            await candidate.doc_status.upsert(statuses)
        if has_content:
            await candidate.doc_status.index_done_callback()
            await candidate._insert_done()
        manifest = {"revision": generation, "generation": attempt, "status": "processed",
                    "documents": [{"id": d["id"], "path": d["path"], "sha256": d["sha256"]} for d in documents],
                    "entities": len(kg["entities"]), "relationships": len(kg["relationships"]),
                    "embedding_model": os.environ["EMBEDDING_MODEL"], "embedding_dim": int(os.environ["EMBEDDING_DIM"]),
                    "adapter_version": ADAPTER_VERSION}
        save(folder / "manifest.json", manifest)
        save(folder / "corpus.json", documents)
        async with lock:
            old = proxies[0].target
            save(POINTER, manifest)
            proxies[0].target = candidate
            active_manifest = manifest
            candidate = None
            try:
                await old.finalize_storages()
            except Exception:
                # The committed generation remains valid even if old storage cleanup fails.
                pass
        save(JOB, manifest)
    except Exception as error:
        save(JOB, {"status": "failed", "revision": generation, "error": str(error), "previous_index_preserved": True})
    finally:
        if candidate is not None:
            await candidate.finalize_storages()


async def authorize(x_api_key: str = Header(default="")):
    expected = os.environ.get("LIGHTRAG_API_KEY", "")
    if not expected or not secrets.compare_digest(expected, x_api_key):
        raise HTTPException(401, "Valid local API key required")


initialize_config()
upstream.LightRAG = make_rag
app = upstream.create_app(global_args)


@app.middleware("http")
async def guard(request, call_next):
    path = request.url.path
    read_only_post = request.method == "POST" and path == "/documents/paginated"
    if path.startswith(("/query", "/api/chat", "/api/generate")) or (path.startswith("/documents") and request.method not in ("GET", "HEAD") and not read_only_post):
        return JSONResponse({"detail": "Use Codex MCP tools: submit_curated_knowledge / search_knowledge. Generation is disabled."}, status_code=409)
    if path.startswith(("/graphs", "/graph", "/documents")):
        async with lock:
            return await call_next(request)
    return await call_next(request)


@app.post("/memory/sync", dependencies=[Depends(authorize)])
async def submit(corpus: Corpus):
    global task
    if task is not None and not task.done():
        raise HTTPException(409, "A corpus revision is already being built")
    if len({d.get("id") for d in corpus.documents}) != len(corpus.documents):
        raise HTTPException(400, "Duplicate document identity")
    try:
        payload_for(corpus.documents)
    except (ValueError, KeyError, TypeError) as error:
        raise HTTPException(400, str(error))
    revision = encode({"documents": corpus.documents, "model": os.environ["EMBEDDING_MODEL"], "dim": os.environ["EMBEDDING_DIM"], "adapter_version": ADAPTER_VERSION})
    if active_manifest.get("revision") == revision:
        return {**active_manifest, "status": "already_processed"}
    save(JOB, {"status": "queued", "revision": revision})
    task = asyncio.create_task(rebuild(corpus.documents, revision))
    return {"status": "accepted_pending_processing", "revision": revision}


@app.get("/memory/status", dependencies=[Depends(authorize)])
async def status():
    job = load(JOB, {"status": "idle"})
    if job.get("status") in ("queued", "processing") and (task is None or task.done()):
        job = {**job, "status": "interrupted", "previous_index_preserved": True}
    return {"active": active_manifest, "job": job, "generation_enabled": False,
            "embedding_model": os.environ["EMBEDDING_MODEL"]}


@app.post("/memory/search", dependencies=[Depends(authorize)])
async def search(request: Retrieval):
    if not active_manifest:
        return {"status": "empty", "message": "No curated documents indexed yet", "data": {"references": []}}
    mode = "mix" if request.hl_keywords or request.ll_keywords else "naive"
    params = QueryParam(mode=mode, hl_keywords=request.hl_keywords, ll_keywords=request.ll_keywords,
                        top_k=request.top_k, chunk_top_k=request.top_k, enable_rerank=False,
                        max_total_tokens=6000, max_entity_tokens=1500, max_relation_tokens=2000)
    async with lock:
        if request.expected_revision is not None and active_manifest.get("revision") != request.expected_revision:
            raise HTTPException(409, "The requested reader index is no longer active")
        result = await proxies[0].target.aquery_data(request.query, params)
        # Keep results, canonical sources and revision pinned to the same generation.
        sources = {d["id"] + ".md": d["path"] for d in active_manifest.get("documents", [])}
        for records in result.get("data", {}).values():
            if isinstance(records, list):
                for record in records:
                    if isinstance(record, dict) and record.get("file_path") in sources:
                        record["file_path"] = sources[record["file_path"]]
        return {**result, "answer_producer": "codex", "generation_enabled": False, "revision": active_manifest.get("revision")}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9621)
