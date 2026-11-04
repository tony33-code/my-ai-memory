---
type: github
status: processed
created: 2026-11-05
record_kind: knowledge_card
card_id: craft-anything
subcategory: AI 游戏与互动创作
graph_include: true
summary: Craft Anything 是一个早期 Rust 工具，按 Study、Build、Check、Ready 流程从界面参考重建应用或游戏，并可由
  Claude Code 作为构建器。
key_points:
- README 将其标为 early alpha，部分能力仍不完整。
- 项目明确禁止用来绕过 DRM、登录或反作弊，也要求尊重商标、照片与文本版权。
- CLI/MCP 可触发依赖安装和构建命令；其文档提示谨慎授予持续授权。
repositories:
- https://github.com/storytold/craft-anything
archive_manifests:
- storage/repositories/storytold/craft-anything/versions/078cf0c4842c72d0b3d86a8c208515e2223510cc/manifest.json
discovery_urls:
- https://github.com/storytold/craft-anything
---

# Craft Anything：界面参考驱动的应用重建

## 项目要点

固定版本 README 描述一个 Rust 工具链，通过 Study → Build → Check → Ready 把参考界面、应用或游戏转成可构建项目；Claude Code 可作为构建器，工具提供 CLI 与 MCP 接口。仓库把目标定位为 clean-room 重建，并将流程拆成研究、实现和检查阶段。

## 限制与责任边界

README 将项目标为 early alpha，部分功能仍未完成。项目的负责任使用说明禁止绕过 DRM、登录墙或反作弊系统，并提醒用户不能在未获权时复制标识、照片和文本。安装依赖与构建步骤会运行命令；README 提醒审阅授权范围，持续允许命令会扩大后续执行权限。本次仅阅读和归档，未运行项目或生成构建物。

## 许可

README 声明 MIT 或 Apache-2.0 双许可。

## 来源

- Repository: https://github.com/storytold/craft-anything
- Discovery URL: https://github.com/storytold/craft-anything
- Capture record: `tools/2026-11-02-172953.md`
- Archived code: `storage/repositories/storytold/craft-anything/mirror.git`
- Commit: `078cf0c4842c72d0b3d86a8c208515e2223510cc`
- README: https://github.com/storytold/craft-anything/blob/078cf0c4842c72d0b3d86a8c208515e2223510cc/README.md
- Archive manifest: `storage/repositories/storytold/craft-anything/versions/078cf0c4842c72d0b3d86a8c208515e2223510cc/manifest.json`
- Checked: 2026-11-05; manifest reports a complete fixed-commit archive.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:storytold/craft-anything","label":"Craft Anything","type":"project"},{"id":"workflow:study-build-check-ready","label":"Study → Build → Check → Ready","type":"workflow"},{"id":"interface:claude-code","label":"Claude Code 构建器","type":"interface"}],"edges":[{"source":"project:storytold/craft-anything","target":"workflow:study-build-check-ready","relation":"README 将实现过程划分为 Study、Build、Check 与 Ready 阶段","status":"source_claim","evidence":"https://github.com/storytold/craft-anything/blob/078cf0c4842c72d0b3d86a8c208515e2223510cc/README.md"},{"source":"project:storytold/craft-anything","target":"interface:claude-code","relation":"README 描述 Claude Code 可作为该工具链的构建器","status":"source_claim","evidence":"https://github.com/storytold/craft-anything/blob/078cf0c4842c72d0b3d86a8c208515e2223510cc/README.md"}]}
```


## Capture Provenance

- `tools/2026-11-03-163817.md`
