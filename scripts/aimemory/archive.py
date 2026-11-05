"""Content archives. Nothing downloaded here is executed."""
from __future__ import annotations

import json
import hashlib
import os
import re
import shutil
import stat
import subprocess
import configparser
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import Request, urlopen
from uuid import uuid4

from .common import digest, http_url, identity, json_read, json_write, now, repository, write

HISTORY_LIMIT_BYTES = 100 * 1_000_000


def git(*args, cwd=None):
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    git_args = list(map(str, args))
    command = ["git", *git_args]
    result = subprocess.run(command, cwd=cwd, capture_output=True,
                            stdin=subprocess.DEVNULL, timeout=600, env=env)
    if result.returncode:
        error = result.stderr.decode("utf-8", "replace")[-1500:]
        network_operation = (any(arg in ("clone", "fetch", "ls-remote") for arg in git_args)
                             and "lfs" not in git_args)
        if network_operation and "github.com" in error and "SSL_ERROR_SYSCALL" in error:
            try:
                # Retry GitHub Git-object TLS failures only; keep the rewrite command-local.
                retry = subprocess.run(["git", "-c", "url.git@github.com:.insteadOf=https://github.com/", *git_args],
                                       cwd=cwd, capture_output=True, stdin=subprocess.DEVNULL,
                                       timeout=600, env=env)
            except (OSError, subprocess.TimeoutExpired) as retry_error:
                raise ValueError("GitHub HTTPS TLS 失败，SSH 回退未完成：" + str(retry_error)) from retry_error
            if retry.returncode:
                raise ValueError("GitHub HTTPS TLS 失败，SSH 回退也失败：" +
                                 retry.stderr.decode("utf-8", "replace")[-1500:])
            return retry.stdout
        raise ValueError("Git 操作失败：" + error)
    return result.stdout


def directory_size(path):
    return sum(item.stat().st_size for item in Path(path).rglob("*") if item.is_file())


def _fetch_shallow_snapshot(url, commit, mirror):
    """Fetch only one commit, replacing an absent or incomplete mirror atomically."""
    mirror = Path(mirror)
    mirror.parent.mkdir(parents=True, exist_ok=True)
    temporary = mirror.parent / (".mirror-shallow-" + uuid4().hex + ".git")
    backup = mirror.parent / (".mirror-previous-" + uuid4().hex + ".git")
    moved_old = False
    try:
        git("init", "--bare", temporary)
        git("--git-dir", temporary, "remote", "add", "origin", url + ".git")
        git("--git-dir", temporary, "fetch", "--depth=1", "--no-tags", "origin",
            f"+{commit}:refs/heads/archive/latest")
        git("--git-dir", temporary, "cat-file", "-e", commit + "^{commit}")
        if not (temporary / "shallow").is_file():
            raise ValueError("固定 commit 获取结果不是浅快照")
        git("--git-dir", temporary, "fsck", "--connectivity-only", commit)
        if mirror.exists():
            os.replace(mirror, backup)
            moved_old = True
        try:
            os.replace(temporary, mirror)
        except Exception:
            if moved_old and backup.exists() and not mirror.exists():
                os.replace(backup, mirror)
                moved_old = False
            raise
        if backup.exists():
            _remove_tree(backup)
    except Exception:
        if temporary.exists():
            _remove_tree(temporary)
        if moved_old and backup.exists() and not mirror.exists():
            os.replace(backup, mirror)
        raise


def _remove_tree(path):
    def retry(function, target, error):
        os.chmod(target, stat.S_IREAD | stat.S_IWRITE | stat.S_IEXEC)
        function(target)
    shutil.rmtree(path, onerror=retry)


def _sha256_file(path):
    value = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def _lfs_objects(mirror, commit, destination):
    """Copy and verify only LFS payloads referenced by this commit."""
    copied = []
    for object_id in _lfs_ids(mirror, commit):
        source = Path(mirror) / "lfs" / "objects" / object_id[:2] / object_id[2:4] / object_id
        if not source.is_file():
            raise ValueError("缺少最新 commit 引用的 Git LFS 对象：" + object_id)
        if _sha256_file(source) != object_id:
            raise ValueError("Git LFS 对象校验失败：" + object_id)
        target = Path(destination) / "lfs" / "objects" / object_id[:2] / object_id[2:4] / object_id
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        copied.append(object_id)
    return copied


def _lfs_ids(mirror, commit):
    result = subprocess.run(
        ["git", "--git-dir", str(mirror), "lfs", "ls-files", "--long", commit],
        capture_output=True, stdin=subprocess.DEVNULL, timeout=600,
        env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
    if result.returncode != 0:
        raise ValueError("无法列出最新 commit 的 Git LFS 对象：" + result.stderr.decode("utf-8", "replace")[-1000:])
    return [match.group(1) for line in result.stdout.decode("utf-8", "replace").splitlines()
            if (match := re.match(r"^([0-9a-f]{64})\s", line))]


def compact_mirror(root, base, commit, threshold_bytes=HISTORY_LIMIT_BYTES):
    """Replace an oversized mirror with a verified one-commit bare snapshot."""
    base = Path(base)
    mirror = base / "mirror.git"
    if not mirror.exists():
        raise ValueError("Git 镜像不存在：" + str(mirror))
    size_before = directory_size(mirror)
    is_shallow = (mirror / "shallow").is_file()
    if size_before <= threshold_bytes and not is_shallow:
        return {"status": "below_threshold", "mirror_size_bytes": size_before}
    git("--git-dir", mirror, "cat-file", "-e", commit + "^{commit}")
    reachable_count = int(git("--git-dir", mirror, "rev-list", "--all", "--count").decode().strip())
    already_single = is_shallow and reachable_count == 1

    manifests = []
    for path in sorted((base / "versions").glob("*/manifest.json")):
        data = json_read(path)
        if data.get("kind") == "github":
            manifests.append((path, data))
    current = [(p, d) for p, d in manifests if d.get("commit") == commit]
    if not current:
        raise ValueError("找不到对应 commit 的 GitHub 归档 manifest")
    for _, data in current:
        if not data.get("complete"):
            raise ValueError("最新版本归档不完整，拒绝移除历史")
        for child in data.get("submodules", []):
            child_manifest = Path(root) / child["manifest"]
            if not child_manifest.is_file() or not json_read(child_manifest).get("complete"):
                raise ValueError("子模块归档不完整，拒绝移除历史：" + child.get("path", ""))

    before_tree = git("--git-dir", mirror, "rev-parse", commit + "^{tree}").decode().strip()
    temporary = None if already_single else base / (".mirror-shallow-" + uuid4().hex + ".git")
    backup = base / (".mirror-history-" + uuid4().hex + ".git")
    try:
        lfs = _lfs_ids(mirror, commit)
        for object_id in lfs:
            source = mirror / "lfs" / "objects" / object_id[:2] / object_id[2:4] / object_id
            if not source.is_file() or _sha256_file(source) != object_id:
                raise ValueError("最新 commit 的 Git LFS 对象缺失或校验失败：" + object_id)
        if lfs:
            git("--git-dir", mirror, "lfs", "fsck", "--objects", commit)
        if not already_single:
            remote = git("--git-dir", mirror, "remote", "get-url", "origin").decode("utf-8", "replace").strip()
            git("init", "--bare", temporary)
            git("--git-dir", temporary, "remote", "add", "origin", remote)
            local_source = mirror.resolve().as_uri()
            refspec = f"+{commit}:refs/heads/archive/latest"
            git("--git-dir", temporary, "fetch", "--depth=1", "--no-tags", local_source, refspec)
            git("--git-dir", temporary, "update-ref", "refs/archive/" + commit, commit)
            git("--git-dir", temporary, "symbolic-ref", "HEAD", "refs/heads/archive/latest")
            after_tree = git("--git-dir", temporary, "rev-parse", commit + "^{tree}").decode().strip()
            count = int(git("--git-dir", temporary, "rev-list", "--count", commit).decode().strip())
            if after_tree != before_tree or count != 1 or not (temporary / "shallow").is_file():
                raise ValueError("浅快照 commit 树或历史深度验证失败")
            git("--git-dir", temporary, "fsck", "--connectivity-only", commit)
            retained_lfs = _lfs_objects(mirror, commit, temporary)
            if sorted(retained_lfs) != sorted(lfs):
                raise ValueError("浅快照中的 Git LFS 对象列表不匹配")
            if retained_lfs:
                git("--git-dir", temporary, "lfs", "fsck", "--objects", commit)

        timestamp = now()
        previous_manifest_bytes = {path: path.read_bytes() for path, _ in manifests}
        for path, data in manifests:
            if data.get("commit") == commit:
                data["archive_mode"] = "git-shallow-snapshot"
                data["history_archived"] = False
                data["local_content_retained"] = True
                data["retained_commits"] = [commit]
                if data.get("history_downloaded") is not False:
                    data["history_removed_at"] = data.get("history_removed_at", timestamp)
                    if not already_single:
                        data["mirror_size_before_history_removal_bytes"] = data.get(
                            "mirror_size_before_history_removal_bytes", size_before)
                data["lfs_objects_retained"] = len(lfs)
                warnings = [warning for warning in data.get("warnings", []) if "100 MiB" not in warning and "100 MB" not in warning]
                if data.get("history_downloaded") is False:
                    history_note = "新环境恢复时按 depth=1 直接获取固定 commit；Git 历史未下载。"
                else:
                    history_note = "镜像大于 100 MB（100,000,000 字节）时，本地只保留此固定 commit；Git 历史不保留。"
                data["warnings"] = list(dict.fromkeys(warnings + [history_note]))
            else:
                data["archive_mode"] = "git-shallow-snapshot-superseded"
                data["history_archived"] = False
                data["local_content_retained"] = False
                data["retained_snapshot_commit"] = commit
                data["history_removed_at"] = timestamp
                data["warnings"] = list(dict.fromkeys(data.get("warnings", []) + [
                    f"此历史版本源码已移除；本地仅保留 {commit}。"
                ]))
        moved_old = False
        moved_new = False
        try:
            if not already_single:
                os.replace(mirror, backup)
                moved_old = True
                os.replace(temporary, mirror)
                moved_new = True
            size_after = directory_size(mirror)
            for path, data in manifests:
                if data.get("commit") == commit:
                    data["mirror_size_bytes"] = size_after
                json_write(path, data)
            git("--git-dir", mirror, "fsck", "--connectivity-only", commit)
            final_tree = git("--git-dir", mirror, "rev-parse", commit + "^{tree}").decode().strip()
            final_count = int(git("--git-dir", mirror, "rev-list", "--all", "--count").decode().strip())
            if final_tree != before_tree or final_count != 1 or not (mirror / "shallow").is_file():
                raise ValueError("替换后 Git 快照复核失败")
        except Exception:
            for path, raw in previous_manifest_bytes.items():
                write(path, raw)
            if moved_new and mirror.exists():
                _remove_tree(mirror)
            if moved_old and backup.exists():
                os.replace(backup, mirror)
            raise
        if backup.exists():
            _remove_tree(backup)
        return {"status": "already_shallow" if already_single else "compacted", "commit": commit,
                "mirror_size_before_bytes": size_before, "mirror_size_after_bytes": size_after,
                "history_commits_retained": 1, "lfs_objects_retained": len(lfs)}
    finally:
        if temporary is not None and temporary.exists():
            _remove_tree(temporary)


def compact_repositories(root, threshold_mb=100, remove_stale_snapshot_mirrors=False, progress=None):
    """Apply the repository retention rule to already archived projects."""
    root = Path(root).resolve()
    threshold_bytes = int(threshold_mb * 1_000_000)
    if threshold_bytes <= 0:
        raise ValueError("阈值必须大于 0 MiB")
    results = []
    repository_root = root / "storage/repositories"
    for base in sorted(path for path in repository_root.glob("*/*") if path.is_dir()):
        mirror = base / "mirror.git"
        versions = base / "versions"
        if not mirror.exists() or not versions.exists():
            continue
        size = directory_size(mirror)
        if size <= threshold_bytes:
            continue
        manifests = []
        for path in versions.glob("*/manifest.json"):
            data = json_read(path)
            if data.get("kind") == "github" and data.get("complete") and data.get("local_content_retained") is not False:
                manifests.append((str(data.get("captured", "")), path, data))
        if not manifests:
            results.append({"repository": base.relative_to(repository_root).as_posix(), "status": "skipped",
                            "reason": "没有可验证的完整 GitHub 版本 manifest", "mirror_size_bytes": size})
            continue
        _, _, latest = max(manifests, key=lambda entry: (entry[0], entry[1].as_posix()))
        if progress:
            progress({"repository": base.relative_to(repository_root).as_posix(), "status": "starting",
                      "mirror_size_bytes": size, "commit": latest["commit"]})
        try:
            result = compact_mirror(root, base, latest["commit"], threshold_bytes)
            result["repository"] = base.relative_to(repository_root).as_posix()
            results.append(result)
            if progress:
                progress(result)
        except (OSError, ValueError, KeyError, subprocess.TimeoutExpired) as error:
            result = {"repository": base.relative_to(repository_root).as_posix(), "status": "failed",
                      "reason": str(error), "mirror_size_bytes": size}
            results.append(result)
            if progress:
                progress(result)

    if remove_stale_snapshot_mirrors:
        for base in sorted(path for path in repository_root.glob("*/*") if path.is_dir()):
            mirror = base / "mirror.git"
            versions = base / "versions"
            if not mirror.exists() or not versions.exists():
                continue
            snapshots = []
            for path in versions.glob("*/manifest.json"):
                data = json_read(path)
                if data.get("kind") == "github-snapshot" and data.get("complete") and data.get("mirror") is None:
                    snapshots.append((path, data))
            if not snapshots:
                continue
            verified = False
            for _, data in snapshots:
                archive_path = (root / data.get("source_archive", "")).resolve()
                source_tree = (root / data.get("source_tree", "")).resolve()
                if (archive_path.is_relative_to(root) and archive_path.is_file()
                        and source_tree.is_relative_to(root) and source_tree.is_dir()
                        and _sha256_file(archive_path) == data.get("source_sha256")):
                    verified = True
                    break
            if not verified:
                results.append({"repository": base.relative_to(repository_root).as_posix(), "status": "skipped",
                                "reason": "残留镜像对应的源码 ZIP 或解压目录校验失败"})
                continue
            removed_size = directory_size(mirror)
            _remove_tree(mirror)
            result = {"repository": base.relative_to(repository_root).as_posix(),
                      "status": "removed_stale_mirror", "mirror_size_before_bytes": removed_size}
            results.append(result)
            if progress:
                progress(result)
    return {"threshold_bytes": threshold_bytes, "results": results}


def download(url, limit=100 * 1024 * 1024):
    request = Request(http_url(url), headers={"User-Agent": "MyAIMemory/0.1"})
    with urlopen(request, timeout=60) as response:
        data = response.read(limit + 1)
    if len(data) > limit:
        raise ValueError("下载超出大小上限；请手动保存后导入")
    return data


def archive_repository(root, url, commit=None, ancestors=(), prefer_shallow=False):
    url = repository(url)
    if len(ancestors) >= 8 or url in ancestors:
        raise ValueError("子模块递归过深或存在循环：" + url)
    owner, name = url.rsplit("/", 2)[1:]
    base = Path(root) / "storage/repositories" / owner / name
    mirror = base / "mirror.git"
    if commit is None:
        ref = git("ls-remote", "--symref", url + ".git", "HEAD").decode()
        match = re.search(r"^([0-9a-f]{40,64})\s+HEAD$", ref, re.M)
        if not match:
            raise ValueError("无法确定仓库默认分支 commit")
        commit = match[1]
    if not re.fullmatch(r"[0-9a-f]{40,64}", commit):
        raise ValueError("commit 格式无效")
    if not mirror.exists():
        if prefer_shallow:
            _fetch_shallow_snapshot(url, commit, mirror)
        else:
            mirror.parent.mkdir(parents=True, exist_ok=True)
            git("clone", "--mirror", "--", url + ".git", mirror)
    elif prefer_shallow:
        try:
            git("--git-dir", mirror, "cat-file", "-e", commit + "^{commit}")
            git("--git-dir", mirror, "fsck", "--connectivity-only", commit)
        except ValueError:
            # A previous interrupted/full download is discarded only after the
            # exact shallow snapshot has been fetched and verified successfully.
            _fetch_shallow_snapshot(url, commit, mirror)
    elif (mirror / "shallow").exists():
        # Do not silently fetch complete branch history back into a snapshot.
        try:
            git("--git-dir", mirror, "cat-file", "-e", commit + "^{commit}")
        except ValueError:
            git("--git-dir", mirror, "fetch", "--depth=1", "--no-tags", "origin",
                f"+{commit}:refs/heads/archive/latest")
    else:
        # Fetch heads without pruning preserved archive refs.
        git("--git-dir", mirror, "fetch", "origin", "+refs/heads/*:refs/heads/*")
    version = base / "versions" / commit
    manifest = version / "manifest.json"
    existing = json_read(manifest) if manifest.exists() else {}
    legacy_path = version / "manifest.github-snapshot.json"
    if existing.get("kind") == "github-snapshot":
        # Preserve the original codeload evidence while rebuilding a verified
        # Git/LFS/submodule archive at exactly the same commit.
        if not legacy_path.exists():
            write(legacy_path, manifest.read_bytes())
    if existing.get("kind") == "github" and existing.get("complete"):
        if prefer_shallow and (mirror / "shallow").is_file():
            existing["history_downloaded"] = False
            json_write(manifest, existing)
        if existing.get("kind") == "github" and ((mirror / "shallow").exists() or directory_size(mirror) > HISTORY_LIMIT_BYTES):
            compact_mirror(root, base, commit)
            return json_read(manifest)
        return existing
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
                    child = archive_repository(root, target, oid, ancestors + (url,), prefer_shallow=prefer_shallow)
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
    if legacy_path.exists():
        data["legacy_manifest"] = legacy_path.relative_to(root).as_posix()
    if prefer_shallow:
        data["history_downloaded"] = not (mirror / "shallow").is_file()
    json_write(manifest, data)
    if data["complete"] and ((mirror / "shallow").exists() or directory_size(mirror) > HISTORY_LIMIT_BYTES):
        compact_mirror(root, base, commit)
        data = json_read(manifest)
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
