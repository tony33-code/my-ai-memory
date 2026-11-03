---
type: x
status: processed
created: 2026-10-18
record_kind: knowledge_card
card_id: claude-quickstarts
graph_include: true
summary: "@ryrenz 的 X 帖推荐 anthropics/claude-quickstarts；仓库提供 Claude API 应用和 Agent 起步项目，Browser 与 Computer 示例不适合作为生产代码。未本机运行。"
key_points:
- "示例涵盖客服、金融、浏览器/计算机操作、自主编码和 MCP。"
- "运行示例需要 Claude API key；许可为 MIT。"
- "Browser Toolset 与 Computer Toolset 是最小示例，不是生产实现。"
repositories:
- https://github.com/anthropics/claude-quickstarts
archive_manifests:
- storage/repositories/anthropics/claude-quickstarts/versions/9ec32b91df50b0d4906cae64b13c6298055ff40d/manifest.json
discovery_urls:
- https://x.com/ryrenz/status/2111261416602681670?s=12
---

# Claude Quickstarts

## 项目要点

Claude Quickstarts 是 Anthropic 的 API 示例集合，帮助开发者把 Claude 接入具体应用、工具或 Agent，而不是可直接交付给终端用户的产品。使用时选一个场景示例，配置 Claude API key 并运行，再按自己的应用改造请求、界面和工具；下面区分可借鉴的演示与生产级实现。

项目包含客服、金融、计算机使用、浏览器使用、自主编码、托管 Agent 聊天及 MCP/API 示例，需要 Claude API key，并声明 MIT。Browser Toolset 与 Computer Toolset 被标为最小示例，不是生产代码。详见[固定版本文档](https://github.com/anthropics/claude-quickstarts/blob/9ec32b91df50b0d4906cae64b13c6298055ff40d/README.md)。

## 判断

适合学习 API 调用和 Agent 工具结构；起步代码不能取代生产环境所需的认证、权限、安全、错误处理和监控。

## 限制

未安装、配置 API key 或运行示例；当前模型名、API 费用和可用性应在使用时查看官方文档。

## 来源

- Repository: https://github.com/anthropics/claude-quickstarts
- Discovery URL: https://x.com/ryrenz/status/2111261416602681670?s=12
- Inbox record: llm/2026-10-18-113910.md
- Captured commit: 9ec32b91df50b0d4906cae64b13c6298055ff40d
- README: https://github.com/anthropics/claude-quickstarts/blob/9ec32b91df50b0d4906cae64b13c6298055ff40d/README.md
- Archive manifest: storage/repositories/anthropics/claude-quickstarts/versions/9ec32b91df50b0d4906cae64b13c6298055ff40d/manifest.json
- Checked: 2026-10-19; complete，无子模块

## Knowledge Graph

```knowledge-graph
{
  "nodes":[
    {"id":"project:anthropics/claude-quickstarts","label":"Claude Quickstarts","type":"project"},
    {"id":"api:anthropic-claude-api","label":"Anthropic Claude API","type":"api"},
    {"id":"protocol:mcp","label":"MCP","type":"protocol"}
  ],
  "edges":[
    {"source":"project:anthropics/claude-quickstarts","target":"api:anthropic-claude-api","relation":"示例展示 Claude API 应用","status":"source_claim","evidence":"https://github.com/anthropics/claude-quickstarts/blob/9ec32b91df50b0d4906cae64b13c6298055ff40d/README.md"},
    {"source":"project:anthropics/claude-quickstarts","target":"protocol:mcp","relation":"包含 MCP 集成示例","status":"source_claim","evidence":"https://github.com/anthropics/claude-quickstarts/blob/9ec32b91df50b0d4906cae64b13c6298055ff40d/README.md"}
  ]
}
```
