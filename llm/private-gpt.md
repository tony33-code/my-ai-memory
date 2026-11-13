---
type: github
status: processed
created: 2026-11-03
record_kind: knowledge_card
card_id: private-gpt
subcategory: ''
graph_include: true
summary: PrivateGPT 为自托管 AI 应用提供 API 层，把消息、文件知识和工具调用接入外部模型服务。
key_points:
- 项目不运行模型；需连接支持 OpenAI 兼容接口的推理服务。
- README 列出引用式检索、工具、MCP、数据库和 CSV 等能力。
- 代码采用 Apache-2.0；README 的快速开始使用 Python 3.11。
repositories:
- https://github.com/zylon-ai/private-gpt
archive_manifests:
- storage/repositories/zylon-ai/private-gpt/versions/42ce052278eff7af28232396ebdcbfcf35297f0d/manifest.json
discovery_urls:
- https://github.com/zylon-ai/private-gpt
---

# PrivateGPT：本地 AI 应用 API 层

## 项目要点

PrivateGPT 是面向本地或自托管模型的应用 API 层，补上从“模型能回答”到“应用能使用”之间的服务能力。它用 Claude Messages API 风格统一处理消息与流式响应，并把文件摄取、向量检索和引用、工具调用、MCP 连接器、数据库查询及 CSV 分析放在同一后端；开发者可据此构建自己的界面或 Agent。内置 `/ui` 是测试工作台，API 才是项目的主要接口。[README](https://github.com/zylon-ai/private-gpt/blob/42ce052278eff7af28232396ebdcbfcf35297f0d/README.md)

使用时先运行兼容的模型与嵌入服务，配置 `OPENAI_API_BASE`、`OPENAI_EMBEDDING_API_BASE` 后启动 `private-gpt serve`；可在 `/ui` 上传资料和试用检索，也可让应用直接调用 API。结果包括普通或流式回复、资料引用及工具返回值，实际回答取决于所连接的模型与数据。[Quickstart](https://github.com/zylon-ai/private-gpt/blob/42ce052278eff7af28232396ebdcbfcf35297f0d/README.md)

## 限制

- README 明确要求另行运行模型服务，并通过 OpenAI 兼容端点连接；PrivateGPT 自身不托管推理模型。
- 功能和兼容性为仓库自述；能力表标记结构化输出、视觉和 Skills 等部分能力依赖模型或仍不完整。本机会话未安装或运行项目。
- LICENSE 为 Apache-2.0。

## 来源

- Repository: https://github.com/zylon-ai/private-gpt
- Discovery URL: https://github.com/zylon-ai/private-gpt
- Capture record: llm/2026-11-03-113652-github-private-gpt.md
- Archived code: storage/repositories/zylon-ai/private-gpt/
- Commit: 42ce052278eff7af28232396ebdcbfcf35297f0d
- README: https://github.com/zylon-ai/private-gpt/blob/42ce052278eff7af28232396ebdcbfcf35297f0d/README.md
- License: https://github.com/zylon-ai/private-gpt/blob/42ce052278eff7af28232396ebdcbfcf35297f0d/LICENSE
- Archive manifest: storage/repositories/zylon-ai/private-gpt/versions/42ce052278eff7af28232396ebdcbfcf35297f0d/manifest.json
- Checked: 2026-11-03; manifest reports complete. The fixed-commit README and LICENSE were read from the local archive.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:zylon-ai/private-gpt", "label": "PrivateGPT", "type": "project"},
    {"id": "interface:claude-api-compatible", "label": "Claude API-style messages interface", "type": "interface"},
    {"id": "protocol:mcp", "label": "Model Context Protocol", "type": "protocol"},
    {"id": "license:apache-2.0", "label": "Apache License 2.0", "type": "license"}
  ],
  "edges": [
    {"source": "project:zylon-ai/private-gpt", "target": "interface:claude-api-compatible", "relation": "README describes the Messages API as Claude API-style", "status": "source_claim", "evidence": "https://github.com/zylon-ai/private-gpt/blob/42ce052278eff7af28232396ebdcbfcf35297f0d/README.md"},
    {"source": "project:zylon-ai/private-gpt", "target": "protocol:mcp", "relation": "README lists MCP connectors", "status": "source_claim", "evidence": "https://github.com/zylon-ai/private-gpt/blob/42ce052278eff7af28232396ebdcbfcf35297f0d/README.md"},
    {"source": "project:zylon-ai/private-gpt", "target": "license:apache-2.0", "relation": "Repository LICENSE grants Apache-2.0", "status": "source_claim", "evidence": "https://github.com/zylon-ai/private-gpt/blob/42ce052278eff7af28232396ebdcbfcf35297f0d/LICENSE"}
  ]
}
```
