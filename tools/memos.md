---
type: github
status: processed
created: 2026-11-05
record_kind: knowledge_card
card_id: memos
subcategory: 产品使用与订阅经验
graph_include: true
summary: Memos 是可自托管的轻量笔记服务，以时间线组织 Markdown 笔记并提供标签、分享和 API/MCP 接入。
key_points:
- Docker 快速启动把数据保存到主机的 ~/.memos；部署前需确认持久卷位置和备份策略。
- README 对低于 v0.31.0 的升级路径给出逐步迁移要求。
- 仓库声明 MIT；本次仅核对文档，未部署实例。
repositories:
- https://github.com/usememos/memos
archive_manifests:
- storage/repositories/usememos/memos/versions/b40d8a7b573774c52b022c8d6537d6baf2129dc0/manifest.json
discovery_urls:
- https://github.com/usememos/memos
---

# Memos：自托管笔记时间线

## 项目要点

固定版本 README 将 Memos 描述为可自托管的轻量笔记服务，以时间线记录 Markdown 内容，并提供标签、分享控制、Web clipper、API 与 MCP 接口。Docker 快速启动示例把数据存放在用户目录下的 `~/.memos`。

## 升级与运行

README 提醒从低于 v0.31.0 的版本升级时按迁移说明经过 v0.31.0。自托管部署应显式确认容器卷和主机目录映射，避免按默认示例运行后找不到数据。本次未部署实例、测试 API 或迁移数据。

## 许可

仓库声明 MIT 许可。

## 来源

- Repository: https://github.com/usememos/memos
- Discovery URL: https://github.com/usememos/memos
- Capture record: `tools/2026-11-04-160633.md`
- Archived code: `storage/repositories/usememos/memos/mirror.git`
- Commit: `b40d8a7b573774c52b022c8d6537d6baf2129dc0`
- README: https://github.com/usememos/memos/blob/b40d8a7b573774c52b022c8d6537d6baf2129dc0/README.md
- Archive manifest: `storage/repositories/usememos/memos/versions/b40d8a7b573774c52b022c8d6537d6baf2129dc0/manifest.json`
- Checked: 2026-11-05; manifest reports a complete fixed-commit snapshot. The original mirror exceeded 100 MB, so Git history is not retained.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:usememos/memos","label":"Memos","type":"project"},{"id":"capability:self-hosted-notes","label":"自托管笔记","type":"capability"},{"id":"interface:memos-api-mcp","label":"API 与 MCP","type":"interface"}],"edges":[{"source":"project:usememos/memos","target":"capability:self-hosted-notes","relation":"README 描述按时间线保存 Markdown 笔记的自托管服务","status":"source_claim","evidence":"https://github.com/usememos/memos/blob/b40d8a7b573774c52b022c8d6537d6baf2129dc0/README.md"},{"source":"project:usememos/memos","target":"interface:memos-api-mcp","relation":"README 列出 API 与 MCP 接入方式","status":"source_claim","evidence":"https://github.com/usememos/memos/blob/b40d8a7b573774c52b022c8d6537d6baf2129dc0/README.md"}]}
```
