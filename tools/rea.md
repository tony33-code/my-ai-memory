---
type: x
status: processed
created: 2026-10-15
record_kind: knowledge_card
card_id: rea
subcategory: 开发与设计参考
graph_include: true
summary: "REA 是通过 MCP 调用多类逆向分析工具的工作台；目标类型和分析质量仍需按具体工具、许可与环境核实，本机未运行。"
key_points:
- "项目列出的目标包括 native、JS/Electron、.NET、Android、Web、WASM 和 EVM。"
- "部分目标依赖 Hopper、Ghidra、IDA、JADX 等独立工具。"
- "兼容性和分析报告质量未在本机验证。"
repositories:
- https://github.com/morluto/rea
archive_manifests:
- storage/repositories/morluto/rea/versions/9af0b6113c81803f88ec7d242e8fabaaa5d7f1f3/manifest.json
discovery_urls:
- https://x.com/qwerty__cs/status/2110345831635452411?s=12
---

# REA

## 项目要点

REA 是通过 MCP 调用多种逆向分析工具的工作台，目的是把不同目标程序的检查入口和证据组织到同一工作流中。用户提供待分析目标并连接合适工具，系统调用分析器后返回带证据和限制的发现；实际覆盖范围取决于目标类型、安装工具与许可。

目标覆盖 native、JavaScript/Electron、.NET、Android、网站、WASM 与 EVM。运行需要 Node.js；部分目标还需 Hopper、Ghidra、IDA 或 JADX 等独立工具。项目强调分析结果应附证据和限制，详见[固定版本文档](https://github.com/morluto/rea/blob/9af0b6113c81803f88ec7d242e8fabaaa5d7f1f3/README.md)。

## 判断

它通过 MCP 统一调用不同逆向工具，但各目标仍需满足对应的工具、许可和版本要求。动态分析应在隔离环境运行。

## 限制

未安装依赖、启动 MCP 或对样本执行分析；没有验证兼容性或结果质量。

## 来源

- Repository: https://github.com/morluto/rea
- Discovery URL: https://x.com/qwerty__cs/status/2110345831635452411?s=12
- Inbox record: tools/2026-10-15-132457.md
- Captured commit: 9af0b6113c81803f88ec7d242e8fabaaa5d7f1f3
- README: https://github.com/morluto/rea/blob/9af0b6113c81803f88ec7d242e8fabaaa5d7f1f3/README.md
- Archive manifest: storage/repositories/morluto/rea/versions/9af0b6113c81803f88ec7d242e8fabaaa5d7f1f3/manifest.json
- Checked: 2026-10-19; 五个子模块均固定 commit 归档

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
