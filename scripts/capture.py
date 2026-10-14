#!/usr/bin/env python3
"""Save a shared URL as a Markdown Inbox item, optionally creating it on GitHub."""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import sys
import unicodedata
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
API_VERSION = "2026-03-10"


def source_for(host: str) -> tuple[str, str]:
    host = host.lower().rstrip(".")
    if host == "github.com" or host.endswith(".github.com"):
        return "github", "GitHub"
    if host == "x.com" or host.endswith(".x.com") or host == "twitter.com" or host.endswith(".twitter.com"):
        return "x", "X"
    return "web", host


def title_from_url(url: str, source_type: str) -> str:
    parsed = urlsplit(url)
    parts = [part for part in parsed.path.split("/") if part]

    if source_type == "github" and len(parts) >= 2:
        candidate = parts[1]
    elif source_type == "x" and len(parts) >= 3 and parts[-2] == "status":
        candidate = f"X post by {parts[0]}"
    elif parts:
        candidate = parts[-1]
    else:
        candidate = parsed.hostname or "saved-link"

    candidate = re.sub(r"\.git$", "", candidate, flags=re.IGNORECASE)
    candidate = re.sub(r"[-_]+", " ", candidate)
    return " ".join(candidate.split()).strip() or "Saved link"


def slugify(value: str) -> str:
    ascii_text = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", ascii_text).strip("-").lower()
    return slug or "saved-link"


def validate_url(value: str) -> str:
    normalized = value.strip()
    if any(character.isspace() or ord(character) < 32 for character in normalized):
        raise ValueError("URL 中不能包含空白或控制字符；空格请使用 %20 编码。")
    parsed = urlsplit(normalized)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise ValueError("URL 必须以 http:// 或 https:// 开头，并包含有效主机名。")
    return normalized


def make_markdown(
    *, url: str, title: str, source_type: str, source: str, created: str, note: str, content: str
) -> str:
    captured = content.strip() or "仅保存链接，待后续分析。"
    notes = note.strip() or "待 AI 分析。"
    return (
        f"---\ntype: {source_type}\nstatus: inbox\ncreated: {created}\n---\n\n"
        f"# {title}\n\n## Source\n\n{source}\n\n## URL\n\n{url}\n\n"
        f"## Captured Content\n\n{captured}\n\n## Notes\n\n{notes}\n"
    )


def choose_path(directory: Path, stem: str) -> Path:
    candidate = directory / f"{stem}.md"
    suffix = 2
    while candidate.exists():
        candidate = directory / f"{stem}-{suffix}.md"
        suffix += 1
    return candidate


def upload_to_github(*, repository: str, token: str, relative_path: str, markdown: str, branch: str | None) -> str:
    encoded_path = quote(relative_path, safe="/")
    endpoint = f"https://api.github.com/repos/{repository}/contents/{encoded_path}"
    payload: dict[str, str] = {
        "message": f"inbox: capture {Path(relative_path).stem}",
        "content": base64.b64encode(markdown.encode("utf-8")).decode("ascii"),
    }
    if branch:
        payload["branch"] = branch

    request = Request(
        endpoint,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        method="PUT",
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": API_VERSION,
            "User-Agent": "my-ai-memory-capture/1.0",
            "Content-Type": "application/json; charset=utf-8",
        },
    )
    with urlopen(request, timeout=30) as response:
        response.read()
        return f"GitHub 已创建（HTTP {response.status}）"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="将 URL 保存为 my-ai-memory Inbox Markdown 文件。")
    parser.add_argument("url", help="要收藏的 http(s) URL")
    parser.add_argument("--title", help="自定义标题；默认从 URL 推断")
    parser.add_argument("--note", default="", help="收藏备注")
    parser.add_argument("--content", default="", help="分享时附带的文本内容")
    parser.add_argument("--push", action="store_true", help="同时通过 GitHub Contents API 创建远端文件")
    parser.add_argument("--repository", default=os.environ.get("GITHUB_REPOSITORY"), help="OWNER/REPOSITORY；默认读取 GITHUB_REPOSITORY")
    parser.add_argument("--branch", help="目标分支；省略时使用仓库默认分支")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        url = validate_url(args.url)
        parsed = urlsplit(url)
        source_type, source = source_for(parsed.hostname or "")
        title = re.sub(r"[\x00-\x1f\x7f]", " ", args.title or title_from_url(url, source_type))
        title = " ".join(title.split()).strip()
        if not title:
            raise ValueError("标题不能为空。")

        now = datetime.now().astimezone()
        stem = f"{now:%Y-%m-%d-%H%M%S}-{source_type}-{slugify(title)}"
        markdown = make_markdown(
            url=url,
            title=title,
            source_type=source_type,
            source=source,
            created=now.strftime("%Y-%m-%d"),
            note=args.note,
            content=args.content,
        )

        inbox_dir = ROOT / "inbox"
        inbox_dir.mkdir(parents=True, exist_ok=True)
        output_path = choose_path(inbox_dir, stem)
        output_path.write_text(markdown, encoding="utf-8", newline="\n")
        print(f"已保存：{output_path.relative_to(ROOT).as_posix()}")

        if args.push:
            token = os.environ.get("GITHUB_TOKEN", "").strip()
            if not args.repository or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", args.repository):
                print("上传失败：请设置 GITHUB_REPOSITORY=OWNER/REPOSITORY。", file=sys.stderr)
                return 1
            if not token:
                print("上传失败：请设置 GITHUB_TOKEN；本地文件已保留。", file=sys.stderr)
                return 1
            try:
                message = upload_to_github(
                    repository=args.repository,
                    token=token,
                    relative_path=output_path.relative_to(ROOT).as_posix(),
                    markdown=markdown,
                    branch=args.branch,
                )
                print(message)
            except HTTPError as error:
                print(f"GitHub 上传失败（HTTP {error.code}）；本地文件已保留。", file=sys.stderr)
                return 1
            except (URLError, TimeoutError, OSError) as error:
                print(f"GitHub 上传失败（网络错误：{error}）；本地文件已保留。", file=sys.stderr)
                return 1

        return 0
    except ValueError as error:
        print(f"错误：{error}", file=sys.stderr)
        return 2
    except OSError as error:
        print(f"无法写入 Inbox 文件：{error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
