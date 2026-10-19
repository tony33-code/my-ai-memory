---
type: x
status: processed
created: 2026-10-15
record_kind: knowledge_card
card_id: rea
subcategory: 开发与设计参考
graph_include: true
summary: REA 是 morluto 发布的 MCP 逆向工程工具，README 自述覆盖二进制、应用与运行时分析。固定 commit、源码和五个子模块已完整归档；未本机运行。
key_points:
- README 列出 native、JS/Electron、.NET、Android、Web、WASM、EVM 等目标。
- 部分目标依赖 Hopper、Ghidra、IDA、JADX 等独立工具。
- 工具分析能力及报告质量未本机验证。
repositories:
- https://github.com/morluto/rea
archive_manifests:
- storage/repositories/morluto/rea/versions/9af0b6113c81803f88ec7d242e8fabaaa5d7f1f3/manifest.json
discovery_urls:
- https://x.com/qwerty__cs/status/2110345831635452411?s=12
---

# REA

## Overview

REA 是提供 MCP 逆向工程入口的项目。此卡依据固定 commit 根 README 整理定位和限制，不代表本机部署或验证。

## Source

- Repository: https://github.com/morluto/rea
- Discovery URL: https://x.com/qwerty__cs/status/2110345831635452411?s=12
- Inbox record: tools/2026-10-15-132457.md
- Captured commit: 9af0b6113c81803f88ec7d242e8fabaaa5d7f1f3
- README: https://github.com/morluto/rea/blob/9af0b6113c81803f88ec7d242e8fabaaa5d7f1f3/README.md
- Archive manifest: storage/repositories/morluto/rea/versions/9af0b6113c81803f88ec7d242e8fabaaa5d7f1f3/manifest.json
- Checked: 2026-10-19; 五个子模块均固定 commit 归档

## Repository Description

README 自述可分析 native、JavaScript/Electron、.NET、Android、网站、WASM 与 EVM 等目标，并强调发现结果包含证据和限制。README 列出 Node.js 版本要求；特定目标还需 Hopper、Ghidra、IDA、JADX 等工具。详见[固定 README](https://github.com/morluto/rea/blob/9af0b6113c81803f88ec7d242e8fabaaa5d7f1f3/README.md)。

## Analysis

价值在于统一不同逆向工具入口。README 的支持范围不等于所有目标都能在单一环境工作；还需满足目标对应的工具、许可和版本要求。动态分析应在隔离环境运行。

## Unknowns and Limits

未安装依赖、启动 MCP 或对样本执行分析；没有验证兼容性或结果质量。

## Knowledge Graph

```knowledge-graph
{
  "nodes":[
    {"id":"project:morluto/rea","label":"REA","type":"project"},
    {"id":"protocol:mcp","label":"MCP","type":"protocol"},
    {"id":"topic:software-reverse-engineering","label":"软件逆向工程","type":"topic"}
  ],
  "edges":[
    {"source":"project:morluto/rea","target":"protocol:mcp","relation":"提供 MCP 逆向分析入口","status":"source_claim","evidence":"https://github.com/morluto/rea/blob/9af0b6113c81803f88ec7d242e8fabaaa5d7f1f3/README.md"},
    {"source":"project:morluto/rea","target":"topic:software-reverse-engineering","relation":"README 定位为跨目标逆向工程工具","status":"source_claim","evidence":"https://github.com/morluto/rea/blob/9af0b6113c81803f88ec7d242e8fabaaa5d7f1f3/README.md"}
  ]
}
```
