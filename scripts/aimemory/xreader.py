"""Free gallery-dl adapter; results require Codex review."""
import json
import subprocess
import sys
from .common import identity


def read_x(url, cookies=None):
    source_id = identity(url)
    if not source_id.startswith("x-"):
        raise ValueError("read-x 仅接受 X status 链接")
    command = [sys.executable, "-m", "gallery_dl", "--ignore-config", "--dump-json",
               "-o", "extractor.twitter.text-tweets=true", "-o", "extractor.twitter.replies=false"]
    if cookies:
        command += ["--cookies", str(cookies)]
    command.append(url)
    process = subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True, timeout=180)
    if process.returncode:
        raise ValueError("gallery-dl 读取失败；可提供本机 Netscape Cookie 文件或改用浏览器。记录仍留在 Inbox")
    messages = json.loads(process.stdout.decode("utf-8"))
    metadata, media = None, []
    for row in messages:
        if len(row) < 3 or not isinstance(row[2], dict) or str(row[2].get("tweet_id")) != source_id[2:]:
            continue
        if row[0] == 2:
            metadata = row[2]
        if row[0] == 3:
            media.append({"url": row[1], "extension": "." + row[2].get("extension", "bin")})
    if not metadata or not metadata.get("content"):
        raise ValueError("未获取目标推文正文；不会把回复或标题当作原帖")
    author = metadata.get("author", {})
    author = (author.get("name") or author.get("nick")) if isinstance(author, dict) else str(author)
    return {"url": url, "author": author, "published": metadata.get("date"),
            "text": metadata["content"], "media": media, "media_complete": False,
            "review_required": "核对原帖、附件、上下文；核对后设置 media_complete=true。项目介绍先分流，无需归档本帖。"}
