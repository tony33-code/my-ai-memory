from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import stat
import sys
import tempfile
from pathlib import Path, PurePosixPath


SCHEMA_VERSION = 1
INDEX_NAME = "storage-sync-index.json"
SYNC_ROOTS = ("storage/posts", "storage/web")
CHUNK_SIZE = 1024 * 1024
VERSION_DIR = ".stversions"
SYNCTHING_MARKER_DIR = ".stfolder"


class IndexErrorDetail(ValueError):
    pass


def has_reparse_point(path: Path) -> bool:
    info = path.lstat()
    if stat.S_ISLNK(info.st_mode):
        return True
    reparse_flag = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)
    return bool(getattr(info, "st_file_attributes", 0) & reparse_flag)


def file_record(path: Path) -> dict[str, int | str]:
    before = path.stat()
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(CHUNK_SIZE):
            digest.update(chunk)
        after = os.fstat(stream.fileno())
    # Windows' st_ctime has creation-time semantics and can differ between
    # stat() and fstat(); size and mtime are the stable mutation indicators.
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise IndexErrorDetail(f"扫描期间文件发生变化，请稍后重试：{path}")
    return {"size": after.st_size, "sha256": digest.hexdigest()}


def scan_storage(root: Path) -> dict[str, dict[str, int | str]]:
    files: dict[str, dict[str, int | str]] = {}
    casefolded: dict[str, str] = {}
    for relative_root in SYNC_ROOTS:
        folder = root / Path(relative_root)
        if not folder.is_dir():
            raise IndexErrorDetail(f"同步目录不存在或不是目录：{relative_root}")
        for current, directory_names, file_names in os.walk(folder, topdown=True, followlinks=False):
            current_path = Path(current)
            retained_dirs = []
            for name in directory_names:
                candidate = current_path / name
                if name.casefold() == VERSION_DIR.casefold():
                    continue
                if current_path == folder and name.casefold() == SYNCTHING_MARKER_DIR.casefold():
                    continue
                if has_reparse_point(candidate):
                    raise IndexErrorDetail(f"同步目录中发现符号链接或重解析点：{candidate}")
                retained_dirs.append(name)
            directory_names[:] = retained_dirs
            for name in file_names:
                candidate = current_path / name
                if has_reparse_point(candidate):
                    raise IndexErrorDetail(f"同步目录中发现符号链接或重解析点：{candidate}")
                relative = candidate.relative_to(root).as_posix()
                folded = relative.casefold()
                previous = casefolded.get(folded)
                if previous is not None and previous != relative:
                    raise IndexErrorDetail(
                        f"Windows 不区分大小写的路径冲突：{previous} 与 {relative}"
                    )
                casefolded[folded] = relative
                files[relative] = file_record(candidate)
    return dict(sorted(files.items()))


def referenced_manifests(root: Path) -> list[str]:
    references: set[str] = set()
    path_pattern = re.compile(r"storage/(?:posts|web)/[^\s`\"'<>]+manifest\.json")
    for category in ("inbox", "robotics", "llm", "papers", "tools"):
        folder = root / category
        if not folder.exists():
            continue
        for markdown_path in folder.rglob("*.md"):
            try:
                text = markdown_path.read_text(encoding="utf-8-sig")
            except (OSError, UnicodeError) as error:
                raise IndexErrorDetail(f"无法读取 GitHub 记录 {markdown_path}：{error}") from error
            frontmatter = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)", text, re.S)
            if not frontmatter:
                continue
            in_field = False
            for line in frontmatter.group(1).splitlines():
                if line.startswith("archive_manifests:"):
                    in_field = True
                    continue
                if in_field and line and not line[0].isspace() and not line.startswith("#"):
                    in_field = False
                if in_field:
                    references.update(path_pattern.findall(line))
    return sorted(references)


def ensure_manifest_references(root: Path, files: dict[str, dict[str, int | str]]) -> None:
    missing = [path for path in referenced_manifests(root) if path not in files]
    if missing:
        details = "\n".join(f"  {path}" for path in missing[:100])
        more = f"\n  ……另有 {len(missing) - 100} 项" if len(missing) > 100 else ""
        raise IndexErrorDetail(
            "GitHub/本地 Markdown 记录引用的归档 manifest 未登记或缺失：\n"
            + details
            + more
        )


def make_index(files: dict[str, dict[str, int | str]]) -> dict:
    return {
        "schema_version": SCHEMA_VERSION,
        "roots": list(SYNC_ROOTS),
        "files": files,
    }


def read_index(path: Path) -> dict[str, dict[str, int | str]]:
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as error:
        raise IndexErrorDetail(f"找不到清单：{path}") from error
    except (OSError, json.JSONDecodeError) as error:
        raise IndexErrorDetail(f"清单读取失败：{path}：{error}") from error
    if not isinstance(document, dict) or document.get("schema_version") != SCHEMA_VERSION:
        raise IndexErrorDetail("清单格式或 schema_version 不受支持")
    if document.get("roots") != list(SYNC_ROOTS):
        raise IndexErrorDetail("清单同步范围不是 storage/posts 和 storage/web")
    files = document.get("files")
    if not isinstance(files, dict):
        raise IndexErrorDetail("清单缺少 files 映射")
    for relative, record in files.items():
        path_value = PurePosixPath(relative)
        if path_value.is_absolute() or ".." in path_value.parts or "\\" in relative or ":" in relative:
            raise IndexErrorDetail(f"清单中含不安全路径：{relative}")
        if not any(relative.startswith(prefix + "/") for prefix in SYNC_ROOTS):
            raise IndexErrorDetail(f"清单路径超出同步范围：{relative}")
        if (
            not isinstance(record, dict)
            or not isinstance(record.get("size"), int)
            or record["size"] < 0
            or not isinstance(record.get("sha256"), str)
            or len(record["sha256"]) != 64
            or any(char not in "0123456789abcdef" for char in record["sha256"])
        ):
            raise IndexErrorDetail(f"清单记录格式无效：{relative}")
    return dict(sorted(files.items()))


def write_index(path: Path, files: dict[str, dict[str, int | str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(make_index(files), ensure_ascii=False, indent=2) + "\n"
    fd, temporary = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def format_size(value: int) -> str:
    units = ("B", "KiB", "MiB", "GiB", "TiB")
    amount = float(value)
    for unit in units:
        if amount < 1024 or unit == units[-1]:
            return f"{amount:.2f} {unit}" if unit != "B" else f"{value} B"
        amount /= 1024
    return f"{value} B"


def summarize(files: dict[str, dict[str, int | str]]) -> tuple[int, int]:
    return len(files), sum(int(record["size"]) for record in files.values())


def print_paths(label: str, paths: list[str]) -> None:
    if not paths:
        return
    print(f"{label}（{len(paths)}）:")
    for path in paths[:100]:
        print(f"  {path}")
    if len(paths) > 100:
        print(f"  ……另有 {len(paths) - 100} 项")


def init_command(args) -> int:
    index_path = args.root / args.index
    if index_path.exists():
        raise IndexErrorDetail(f"清单已存在，不覆盖：{index_path}")
    files = scan_storage(args.root)
    ensure_manifest_references(args.root, files)
    count, total = summarize(files)
    print(f"初始清单：{count} 个文件，{format_size(total)}")
    if not args.apply:
        print(f"预览模式；加 --apply 写入 {index_path}")
        return 0
    write_index(index_path, files)
    print(f"已写入：{index_path}")
    return 0


def update_command(args) -> int:
    index_path = args.root / args.index
    indexed = read_index(index_path)
    actual = scan_storage(args.root)
    new_paths = sorted(actual.keys() - indexed.keys())
    missing_paths = sorted(indexed.keys() - actual.keys())
    changed_paths = sorted(
        path for path in actual.keys() & indexed.keys() if actual[path] != indexed[path]
    )
    accepted_paths = {path.replace("\\", "/") for path in args.accept_change}
    unknown_acceptances = sorted(accepted_paths - set(changed_paths))
    if unknown_acceptances:
        print_paths("指定接受的路径当前并未变化", unknown_acceptances)
        return 2
    candidate = dict(indexed)
    for path in new_paths:
        candidate[path] = actual[path]
    ensure_manifest_references(args.root, candidate)
    count, total = summarize(actual)
    print(f"本机扫描：{count} 个文件，{format_size(total)}")
    print_paths("待加入的新文件", new_paths)
    print_paths("本机缺失（保留在清单，不作为删除）", missing_paths)
    print_paths("内容与清单哈希不同", changed_paths)
    if not new_paths and not changed_paths:
        if missing_paths:
            print("清单保持不变；本机缺失项仍需从其他设备恢复，再运行 verify。")
        else:
            print("清单无需更新。")
        return 0
    unaccepted_changes = sorted(set(changed_paths) - accepted_paths)
    if unaccepted_changes:
        print_paths("尚未逐项确认的哈希变化", unaccepted_changes)
        print("确认对应来源后，对每个合法变化单独添加 --accept-change <相对路径>。")
        return 2
    if not args.apply:
        print(f"预览模式；加 --apply 更新 {index_path}")
        return 0
    merged = dict(indexed)
    for path in new_paths:
        merged[path] = actual[path]
    for path in accepted_paths:
        if path in changed_paths:
            merged[path] = actual[path]
    ensure_manifest_references(args.root, merged)
    write_index(index_path, dict(sorted(merged.items())))
    print(f"已更新清单：{index_path}（不会移除缺失路径）")
    return 0


def verify_command(args) -> int:
    index_path = args.root / args.index
    expected = read_index(index_path)
    ensure_manifest_references(args.root, expected)
    actual = scan_storage(args.root)
    missing = sorted(expected.keys() - actual.keys())
    unexpected = sorted(actual.keys() - expected.keys())
    changed = sorted(
        path for path in expected.keys() & actual.keys() if expected[path] != actual[path]
    )
    print(f"清单：{len(expected)} 个文件；本机：{len(actual)} 个文件")
    print_paths("缺失文件", missing)
    print_paths("未登记文件", unexpected)
    print_paths("SHA-256 或大小不匹配", changed)
    if missing or unexpected or changed:
        print("校验失败：本机内容与 GitHub 清单不一致。")
        return 1
    count, total = summarize(actual)
    print(f"校验通过：{count} 个文件，{format_size(total)}，路径、大小和 SHA-256 均一致。")
    return 0


def forget_command(args) -> int:
    index_path = args.root / args.index
    indexed = read_index(index_path)
    relative = args.path.replace("\\", "/")
    safe_path = PurePosixPath(relative)
    if safe_path.is_absolute() or ".." in safe_path.parts:
        raise IndexErrorDetail(f"路径不安全：{args.path}")
    if not any(relative.startswith(prefix + "/") for prefix in SYNC_ROOTS):
        raise IndexErrorDetail("只能从 posts 或 web 清单移除文件")
    if relative not in indexed:
        raise IndexErrorDetail(f"清单中不存在此路径：{relative}")
    if (args.root / Path(*safe_path.parts)).exists():
        raise IndexErrorDetail("本机文件仍存在；先按归档删除流程处理文件，再从清单移除")
    if not args.apply:
        print(f"预览：将从清单移除 {relative}")
        print("实际执行需加 --apply，并输入 FORGET 确认。")
        return 0
    answer = input(f"确认从校验基准移除 {relative}？输入 FORGET：").strip()
    if answer != "FORGET":
        print("已取消。")
        return 1
    del indexed[relative]
    write_index(index_path, dict(sorted(indexed.items())))
    print(f"已从清单移除：{relative}。将清单推送到 GitHub 后，在另一台设备拉取并等待 Syncthing 删除同步。")
    return 0


def parse_args():
    default_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(
        description="为 storage/posts 和 storage/web 生成或校验可提交到 GitHub 的 SHA-256 清单。"
    )
    parser.add_argument("--root", type=Path, default=default_root, help="仓库根目录")
    parser.add_argument("--index", default=INDEX_NAME, help=f"相对仓库根目录的清单路径（默认：{INDEX_NAME}）")
    commands = parser.add_subparsers(dest="command", required=True)

    init_parser = commands.add_parser("init", help="首次创建完整基准清单")
    init_parser.add_argument("--apply", action="store_true", help="实际写入清单；默认只预览")
    init_parser.set_defaults(func=init_command)

    update_parser = commands.add_parser("update", help="只登记新文件，保留清单中暂时缺失的路径")
    update_parser.add_argument("--apply", action="store_true", help="实际写入清单；默认只预览")
    update_parser.add_argument("--accept-change", action="append", default=[], metavar="PATH",
                               help="确认并更新一个已有文件的哈希；可重复指定，PATH 相对仓库根目录")
    update_parser.set_defaults(func=update_command)

    verify_parser = commands.add_parser("verify", help="将本机文件与 GitHub 清单逐项校验")
    verify_parser.set_defaults(func=verify_command)

    forget_parser = commands.add_parser("forget", help="从基准清单移除一个已删除的文件")
    forget_parser.add_argument("path", help="相对仓库根目录的路径")
    forget_parser.add_argument("--apply", action="store_true", help="实际修改清单；要求输入 FORGET")
    forget_parser.set_defaults(func=forget_command)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    args.root = args.root.resolve()
    try:
        return args.func(args)
    except (IndexErrorDetail, OSError) as error:
        print(f"错误：{error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
