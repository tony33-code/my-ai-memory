"""Content archives. Nothing downloaded here is executed."""
from __future__ import annotations

import json
import re
import subprocess
import configparser
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import Request, urlopen

from .common import digest, http_url, identity, json_read, json_write, now, repository, write


def git(*args, cwd=None):
    result = subprocess.run(["git", *map(str, args)], cwd=cwd, capture_output=True, timeout=600)
    if result.returncode:
        raise ValueError("Git 操作失败：" + result.stderr.decode("utf-8", "replace")[-1500:])
    return result.stdout


def download(url, limit=100 * 1024 * 1024):
    request = Request(http_url(url), headers={"User-Agent": "MyAIMemory/0.1"})
    with urlopen(request, timeout=60) as response:
        data = response.read(limit + 1)
    if len(data) > limit:
        raise ValueError("下载超出大小上限；请手动保存后导入")
    return data


def archive_repository(root, url, commit=None, ancestors=()):
    url = repository(url)
    if len(ancestors) >= 8 or url in ancestors:
        raise ValueError("子模块递归过深或存在循环：" + url)
    owner, name = url.rsplit("/", 2)[1:]
    base = Path(root) / "storage/repositories" / owner / name
    mirror = base / "mirror.git"
    if not mirror.exists():
        mirror.parent.mkdir(parents=True, exist_ok=True)
        git("clone", "--mirror", "--", url + ".git", mirror)
    else:
        # Fetch heads without pruning preserved archive refs.
        git("--git-dir", mirror, "fetch", "origin", "+refs/heads/*:refs/heads/*")
    if commit is None:
        ref = git("ls-remote", "--symref", url + ".git", "HEAD").decode()
        match = re.search(r"^([0-9a-f]{40,64})\s+HEAD$", ref, re.M)
        if not match:
            raise ValueError("无法确定仓库默认分支 commit")
        commit = match[1]
    if not re.fullmatch(r"[0-9a-f]{40,64}", commit):
        raise ValueError("commit 格式无效")
    version = base / "versions" / commit
    manifest = version / "manifest.json"
    if manifest.exists() and json_read(manifest).get("complete"):
        return json_read(manifest)
    try:
        git("--git-dir", mirror, "cat-file", "-e", commit + "^{commit}")
    except ValueError:
        git("--git-dir", mirror, "fetch", "origin", commit)
        git("--git-dir", mirror, "cat-file", "-e", commit + "^{commit}")
    git("--git-dir", mirror, "update-ref", "refs/archive/" + commit, commit)
    git("--git-dir", mirror, "fsck", "--connectivity-only", commit)
    tree = git("--git-dir", mirror, "ls-tree", "-r", "-z", commit).split(b"\0")
    warnings = []
    files = []
    gitlinks = []
    for row in filter(None, tree):
        info, raw_path = row.split(b"\t", 1)
        path = raw_path.decode("utf-8", "replace")
        mode, kind, oid = info.decode().split()
        if mode == "160000":
            gitlinks.append((path, oid))
        if kind == "blob":
            files.append((path, oid))
    submodules = []
    if gitlinks:
        try:
            config = configparser.ConfigParser(interpolation=None)
            config.read_string(git("--git-dir", mirror, "show", commit + ":.gitmodules").decode("utf-8"))
            mappings = {config[s].get("path", "").strip('"'): config[s].get("url", "").strip('"') for s in config.sections()}
            for path, oid in gitlinks:
                try:
                    target = mappings[path]
                    if target.startswith("."):
                        target = urljoin(url + "/", target)
                    child = archive_repository(root, target, oid, ancestors + (url,))
                    submodules.append({"path": path, "commit": oid, "manifest": child["manifest"]})
                    if not child["complete"]:
                        warnings.append("子模块归档不完整：" + path)
                except (ValueError, KeyError, OSError, subprocess.TimeoutExpired) as error:
                    warnings.append("子模块 " + path + "：" + str(error))
        except (ValueError, OSError, configparser.Error) as error:
            warnings.append("无法读取 .gitmodules：" + str(error))
    # LFS pointers are not actual file contents. Never mark such an archive complete.
    lfs = subprocess.run(["git", "--git-dir", str(mirror), "grep", "-l", "version https://git-lfs.github.com/spec/v1", commit], capture_output=True, timeout=120)
    if lfs.returncode == 0:
        try:
            git("--git-dir", mirror, "lfs", "fetch", "origin", commit)
            git("--git-dir", mirror, "lfs", "fsck", "--objects", commit)
        except (ValueError, subprocess.TimeoutExpired):
            warnings.append("Git LFS 对象下载或校验失败，尚未完整归档")
    elif lfs.returncode != 1:
        raise ValueError("无法检查 Git LFS 内容")
    readmes = sorted((p, oid) for p, oid in files if p.rsplit("/", 1)[-1].lower().startswith("readme"))
    extracted = []
    for path, oid in readmes:
        target = version / "readmes" / (digest(path)[:10] + "-" + re.sub(r"[^\w.-]", "_", path.rsplit("/", 1)[-1]))
        write(target, git("--git-dir", mirror, "cat-file", "blob", oid))
        extracted.append({"source_path": path, "path": target.relative_to(root).as_posix(), "url": url + "/blob/" + commit + "/" + path})
    data = {"kind": "github", "url": url, "commit": commit, "captured": now(),
            "mirror": mirror.relative_to(root).as_posix(), "readmes": extracted,
            "complete": not warnings, "warnings": warnings, "submodules": submodules,
            "manifest": manifest.relative_to(root).as_posix()}
    json_write(manifest, data)
    return data


def archive_post(root, url, input_path):
    """Import an actually read post, including every supplied media item."""
    source = json_read(input_path)
    if identity(source.get("url", "")) != identity(url):
        raise ValueError("正文来源与 Inbox URL 不一致")
    if not source.get("text", "").strip() or not source.get("author") or not source.get("published"):
        raise ValueError("正文导入必须包含 text、author、published")
    if source.get("media_complete") is not True:
        raise ValueError("请核对原帖附件后设置 media_complete: true；无附件时 media: []")
    folder = Path(root) / "storage/posts" / identity(url) / digest(json.dumps(source, sort_keys=True, ensure_ascii=False))[:16]
    errors = []
    media = []
    for index, item in enumerate(source.get("media", [])):
        try:
            if item.get("path"):
                path = Path(input_path).resolve().parent / item["path"]
                payload = path.read_bytes()
            else:
                payload = download(item["url"])
            extension = item.get("extension", ".bin")
            if not re.fullmatch(r"\.[A-Za-z0-9]{1,8}", extension):
                raise ValueError("附件 extension 无效")
            target = folder / "media" / (str(index + 1) + extension)
            write(target, payload)
            media.append({"path": target.relative_to(root).as_posix(), "sha256": digest(payload), "source": item.get("url")})
        except (ValueError, OSError, KeyError) as error:
            errors.append(f"附件 {index + 1}：{error}")
    write(folder / "source.json", json.dumps(source, ensure_ascii=False, indent=2))
    write(folder / "content.md", f"# {source.get('title', 'X post')}\n\n{url}\n\n{source['author']} · {source['published']}\n\n{source['text']}\n")
    manifest = folder / "manifest.json"
    result = {"kind": "x", "url": url, "captured": now(), "complete": not errors,
              "warnings": errors, "media": media, "content": (folder / "content.md").relative_to(root).as_posix(),
              "manifest": manifest.relative_to(root).as_posix()}
    json_write(manifest, result)
    return result


def archive_web(root, url, html_file=None):
    import trafilatura
    raw = Path(html_file).read_bytes() if html_file else download(url, 20 * 1024 * 1024)
    text = trafilatura.extract(raw, include_links=True, include_tables=True, output_format="markdown")
    if not text:
        raise ValueError("无法提取正文；请通过浏览器保存实际页面后用 --html-file 导入")
    folder = Path(root) / "storage/web" / identity(url) / digest(raw)[:16]
    write(folder / "page.html", raw)
    write(folder / "content.md", text)
    manifest = folder / "manifest.json"
    data = {"kind": "web", "url": url, "captured": now(), "complete": True,
            "scope": "原始 HTML 与提取正文；不含外部图片、视频及动态资源，不等同完整离线网页",
            "content": (folder / "content.md").relative_to(root).as_posix(),
            "manifest": manifest.relative_to(root).as_posix()}
    json_write(manifest, data)
    return data
