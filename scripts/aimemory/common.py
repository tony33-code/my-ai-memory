from __future__ import annotations

import hashlib
import json
import os
import re
import tempfile
import time
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

import yaml

CATEGORIES = ("robotics", "llm", "papers", "tools")
TEXT_SUFFIXES = {".html", ".json", ".md", ".txt", ".yaml", ".yml"}


def now():
    return datetime.now(timezone.utc).isoformat()


def digest(value):
    return hashlib.sha256(value if isinstance(value, bytes) else value.encode("utf-8")).hexdigest()


def write(path: Path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = value if isinstance(value, bytes) else value.encode("utf-8")
    fd, temporary = tempfile.mkstemp(dir=path.parent, prefix=".writing-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        for attempt in range(8):
            try:
                os.replace(temporary, path)
                break
            except PermissionError:
                # Windows readers and scanners can briefly deny replacement.
                # Keep the old file intact and retry the same atomic operation.
                if os.name != 'nt' or attempt == 7:
                    raise
                time.sleep(0.1 * (attempt + 1))
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def json_write(path, value):
    write(path, json.dumps(value, ensure_ascii=False, indent=2, default=str) + "\n")


def json_read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


@contextmanager
def mutation(root):
    lock = Path(root) / "storage/.memory.lock"
    lock.parent.mkdir(parents=True, exist_ok=True)
    with lock.open("x", encoding="utf-8") as stream:
        stream.write(str(os.getpid()))
    try:
        yield
    finally:
        lock.unlink(missing_ok=True)


def inside(root, path):
    root = Path(root).resolve()
    path = Path(path)
    path = (path if path.is_absolute() else root / path).resolve()
    if not path.is_relative_to(root):
        raise ValueError("路径必须位于当前项目内")
    return path


def relative(root, path):
    return inside(root, path).relative_to(Path(root).resolve()).as_posix()


def contains_reference(folder, references):
    """Search snapshot text files for exact canonical paths without loading large files."""
    root = Path(folder)
    needles = set()
    for value in references:
        if isinstance(value, str) and value:
            needles.add(value.encode("utf-8"))
            needles.add(value.replace("/", "\\/").encode("utf-8"))
    if not needles or not root.exists():
        return False
    maximum = max(map(len, needles))
    files = [root] if root.is_file() else root.rglob("*")
    for path in files:
        if path.is_symlink():
            raise ValueError("Snapshot contains a symlink: " + str(path))
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        tail = b""
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                data = tail + chunk
                if any(needle in data for needle in needles):
                    return True
                tail = data[-maximum + 1:] if maximum > 1 else b""
    return False


def document(path):
    text = Path(path).read_text(encoding="utf-8-sig")
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)(.*)\Z", text, re.S)
    if not match:
        raise ValueError(f"缺少 YAML Front Matter: {path}")
    meta = yaml.safe_load(match[1])
    if not isinstance(meta, dict):
        raise ValueError(f"Front Matter 必须是映射: {path}")
    return meta, match[2].lstrip("\r\n")


def markdown(meta, body):
    return "---\n" + yaml.safe_dump(meta, allow_unicode=True, sort_keys=False).strip() + "\n---\n\n" + body.rstrip() + "\n"


def http_url(value):
    p = urlsplit(value.strip())
    if p.scheme not in ("https", "http") or not p.hostname or p.username or p.password:
        raise ValueError("必须提供不含凭据的 HTTP(S) URL")
    if any(c.isspace() or ord(c) < 32 for c in value):
        raise ValueError("URL 不能包含空白或控制字符")
    return value.strip()


def repository(value):
    p = urlsplit(http_url(value))
    if p.hostname.lower() != "github.com" or p.port not in (None, 443, 80):
        raise ValueError("项目目标必须是 github.com 仓库地址")
    parts = p.path.strip("/").split("/")
    if len(parts) < 2:
        raise ValueError("仓库地址缺少 owner/repo")
    owner, name = parts[:2]
    if owner.lower() in ("orgs", "users", "search", "topics", "settings", "marketplace", "collections", "features", "login"):
        raise ValueError("此 GitHub 地址不是仓库地址")
    name = re.sub(r"\.git$", "", name)
    if not all(re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*", x) for x in (owner, name)) or name in (".", ".."):
        raise ValueError("仓库名称不合法")
    return f"https://github.com/{owner.lower()}/{name.lower()}"


def source_url(body):
    section = re.search(r"(?mi)^##\s+URL\s*\n(.*?)(?=^##\s|\Z)", body, re.S)
    values = re.findall(r"https?://[^\s<>]+", section[1] if section else body)
    if not values:
        raise ValueError("采集记录中没有 URL")
    return http_url(values[0].rstrip(").,;]"))


def identity(url):
    p = urlsplit(http_url(url))
    if p.hostname.lower() in ("x.com", "www.x.com", "twitter.com", "www.twitter.com"):
        match = re.search(r"/status/(\d+)", p.path)
        if not match:
            raise ValueError("X 仅支持单条 status URL")
        return "x-" + match[1]
    if p.hostname.lower() == "github.com":
        return "github-" + digest(repository(url))[:20]
    return "web-" + digest(url)[:20]


def inbox_items(root):
    result = []
    for path in sorted((Path(root) / "inbox").glob("*.md")):
        try:
            meta, body = document(path)
            if meta.get("status") != "inbox":
                continue
            url = source_url(body)
            candidates = []
            for candidate in re.findall(r"https?://github\.com/[^\s<>)]+", body, re.I):
                try:
                    candidates.append(repository(candidate))
                except ValueError:
                    pass
            result.append({"item": relative(root, path), "url": url, "source_id": identity(url), "metadata": meta,
                           "content": body, "repository_candidates": sorted(set(candidates))})
        except (ValueError, yaml.YAMLError) as error:
            result.append({"item": relative(root, path), "error": str(error)})
    return result


def job_path(root, item):
    item = inside(root, item)
    if item.parent != (Path(root) / "inbox").resolve():
        raise ValueError("待处理记录必须位于 inbox/ 根层")
    meta, body = document(item)
    if meta.get("status") not in ("inbox", "analyzing"):
        raise ValueError("仅处理 status: inbox 或 analyzing 的记录")
    url = source_url(body)
    return Path(root) / "storage" / "jobs" / identity(url), item, meta, url
