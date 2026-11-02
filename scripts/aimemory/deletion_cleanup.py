"""Reversible cleanup of stale cross-card links and captured viewer pages."""

from __future__ import annotations

import re
from datetime import datetime, timedelta, timezone
from pathlib import Path, PurePosixPath

from .common import digest, write
from .graph import cards


_HEADING = re.compile(r"^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$")
_BULLET = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
_CARD_PATH = re.compile(r"(?<![\w./-])[a-z0-9_-]+(?:/[a-z0-9_.-]+)+\.md(?![\w-])", re.I)


def _is_related_heading(line: str) -> bool:
    match = _HEADING.match(line.rstrip("\r\n"))
    return bool(match and re.search(r"\brelated\b|\brelation\b|\u5173\u8054|\u76f8\u5173", match.group(1), re.I))


def _safe_card_path(root: Path, relative_path: str) -> Path:
    parsed = PurePosixPath(relative_path)
    if len(parsed.parts) != 2 or parsed.parts[0] not in ("robotics", "llm", "papers", "tools") or parsed.suffix != ".md":
        raise ValueError("reference cleanup path is outside the knowledge-card directories")
    path = root.joinpath(*parsed.parts)
    if path.is_symlink() or not path.is_file():
        raise ValueError("reference cleanup card is missing or unsafe: " + relative_path)
    return path


def _target_path_pattern(deleted_card_path: str) -> re.Pattern:
    relative_prefix = r'(?:\.\./|\./)*'
    target = re.escape(deleted_card_path)
    return re.compile(r'(?<![\w./-])' + relative_prefix + target +
                      r'(?:#[\w-]+)?(?![\w/-]|\.(?=[A-Za-z0-9_-]))')


def _reference_lines(root: Path, deleted_card_path: str) -> list[tuple[str, int, str, bool]]:
    found = []
    target_pattern = _target_path_pattern(deleted_card_path)
    for card in cards(root):
        if card["path"] == deleted_card_path:
            continue
        path = _safe_card_path(root, card["path"])
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        related_section = False
        for line_number, line in enumerate(lines, 1):
            heading = _HEADING.match(line.rstrip("\r\n"))
            if heading:
                related_section = _is_related_heading(line)
            matches = list(target_pattern.finditer(line))
            if not matches:
                continue
            card_paths = _CARD_PATH.findall(line)
            removable = related_section and bool(_BULLET.match(line)) and len(matches) == 1 and len(card_paths) == 1
            found.append((card["path"], line_number, line, removable))
    return found


def prune_card_references(root: Path, deleted_card_path: str) -> list[dict]:
    """Remove only standalone related-list entries and journal them for restore."""
    found = _reference_lines(root, deleted_card_path)
    unresolved = [(path, line_number) for path, line_number, _, removable in found if not removable]
    if unresolved:
        locations = ", ".join(f"{path}:{line}" for path, line in unresolved)
        raise ValueError("unstructured references to the deleted card need review before deletion: " + locations)

    removals: dict[str, list[dict]] = {}
    for path, line_number, line, _ in found:
        removals.setdefault(path, []).append({"line": line_number, "text": line})

    changes = []
    writes: list[tuple[Path, bytes, bytes, dict]] = []
    for relative_path, removed_lines in removals.items():
        path = _safe_card_path(root, relative_path)
        before = path.read_bytes()
        text = before.decode("utf-8")
        lines = text.splitlines(keepends=True)
        remove_numbers = {item["line"] for item in removed_lines}
        for item in removed_lines:
            if not 1 <= item['line'] <= len(lines) or lines[item['line'] - 1] != item['text']:
                raise RuntimeError("related card changed during reference cleanup: " + relative_path)
        after = "".join(line for number, line in enumerate(lines, 1) if number not in remove_numbers).encode("utf-8")
        record = {"path": relative_path, "before_sha256": digest(before), "after_sha256": digest(after),
                  "removed_lines": removed_lines}
        writes.append((path, before, after, record))

    applied = []
    try:
        for path, before, after, record in writes:
            if digest(path.read_bytes()) != record["before_sha256"]:
                raise RuntimeError("related card changed during reference cleanup: " + record["path"])
            write(path, after)
            applied.append((path, before, after, record))
            changes.append(record)
        remaining = _reference_lines(root, deleted_card_path)
        if remaining:
            locations = ", ".join(f"{path}:{line}" for path, line, _, _ in remaining)
            raise RuntimeError("references remain after cleanup: " + locations)
    except Exception:
        for path, before, after, record in reversed(applied):
            if path.is_file() and digest(path.read_bytes()) == record["after_sha256"]:
                write(path, before)
        raise
    return changes


def restore_card_references(root: Path, changes: list[dict] | None) -> None:
    """Reinsert deletion-pruned relation lines, requiring an unchanged survivor card."""
    if not changes:
        return
    writes: list[tuple[Path, bytes, bytes, dict]] = []
    for record in changes:
        if not isinstance(record, dict) or not isinstance(record.get("path"), str):
            raise ValueError("invalid reference cleanup record")
        path = _safe_card_path(root, record["path"])
        current = path.read_bytes()
        current_sha = digest(current)
        if current_sha == record.get("before_sha256"):
            continue
        if current_sha != record.get("after_sha256"):
            raise RuntimeError("related card changed since deletion; refusing to overwrite it: " + record["path"])
        lines = current.decode("utf-8").splitlines(keepends=True)
        edits = record.get('reference_edits')
        if edits is not None:
            if not isinstance(edits, list):
                raise ValueError('invalid reference edits')
            for item in edits:
                if (not isinstance(item, dict) or not isinstance(item.get('line'), int) or
                        not isinstance(item.get('before'), str) or not isinstance(item.get('after'), str)):
                    raise ValueError('invalid reference edit')
                index = item['line'] - 1
                if item['after'] == '' and index == len(lines):
                    lines.append(item['before'])
                elif not 0 <= index < len(lines) or lines[index] != item['after']:
                    raise RuntimeError('reference line changed since deletion: ' + record['path'])
                else:
                    lines[index] = item['before']
        else:
            removed_lines = record.get("removed_lines")
            if not isinstance(removed_lines, list):
                raise ValueError("invalid removed relation lines")
            for item in sorted(removed_lines, key=lambda entry: entry.get("line", 0)):
                if not isinstance(item, dict) or not isinstance(item.get("line"), int) or not isinstance(item.get("text"), str):
                    raise ValueError("invalid removed relation line")
                index = max(0, min(item["line"] - 1, len(lines)))
                lines.insert(index, item["text"])
        restored = "".join(lines).encode("utf-8")
        if digest(restored) != record.get("before_sha256"):
            raise RuntimeError("reference cleanup checksum mismatch: " + record["path"])
        writes.append((path, current, restored, record))

    applied = []
    try:
        for path, current, restored, record in writes:
            if digest(path.read_bytes()) != record["after_sha256"]:
                raise RuntimeError("related card changed during reference restore: " + record["path"])
            write(path, restored)
            applied.append((path, current, restored, record))
    except Exception:
        for path, current, restored, record in reversed(applied):
            if path.is_file() and digest(path.read_bytes()) == record["before_sha256"]:
                write(path, current)
        raise


def stale_page_snapshots(root: Path, deleted_card_path: str, title: str) -> list[dict]:
    """Find page snapshots showing the deleted card and their paired screenshots."""
    folder = root / ".playwright-mcp"
    if folder.is_symlink() or not folder.is_dir():
        return []
    title_key = title.strip().casefold()
    matched: list[Path] = []
    for snapshot in sorted(folder.glob("page-*.yml")):
        if snapshot.is_symlink() or not snapshot.is_file():
            continue
        content = snapshot.read_text(encoding="utf-8", errors="replace")
        if deleted_card_path not in content and (not title_key or title_key not in content.casefold()):
            continue
        matched.append(snapshot)

    def artifact_time(path: Path):
        match = re.search(r"page-(\d{4}-\d{2}-\d{2}T\d{2}-\d{2}-\d{2}-\d{3})Z$", path.stem)
        if not match:
            return None
        return datetime.strptime(match.group(1), "%Y-%m-%dT%H-%M-%S-%f").replace(tzinfo=timezone.utc)

    matched_times = [instant for snapshot in matched if (instant := artifact_time(snapshot)) is not None]
    paired_screenshots = []
    for screenshot in sorted(folder.glob("page-*.png")):
        if screenshot.is_symlink() or not screenshot.is_file():
            continue
        instant = artifact_time(screenshot)
        if instant is not None and matched_times and min(abs(instant - candidate) for candidate in matched_times) <= timedelta(seconds=10):
            paired_screenshots.append(screenshot)

    return [{"source_path": path.relative_to(root).as_posix(), "kind": "viewer_snapshot", "is_directory": False}
            for path in sorted(set(matched + paired_screenshots))]
