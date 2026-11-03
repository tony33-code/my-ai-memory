---
type: github
status: processed
created: 2026-11-02
record_kind: knowledge_card
card_id: openbot
subcategory: 开发与设计参考
graph_include: true
summary: OpenBot 为多种 AI Agent 提供独立工作区和协作界面，并可连接 Ollama、LM Studio 等本地模型服务。
key_points:
- '当前标为开发预览；默认 Agent 使用 danger-full-access 与 approvalPolicy: never，可读写本地文件、运行命令并访问网络。'
- 根目录许可证为 PolyForm Noncommercial 1.0.0，面向非商业用途。
- local-first 不等于离线运行；连接的模型供应商、浏览网页和部分插件仍使用网络。
repositories:
- https://github.com/nightly-labs/openbot
archive_manifests:
- storage/repositories/nightly-labs/openbot/versions/ac99196e66fe8f9d426433aa5e79d6e999d1c818/manifest.json
discovery_urls:
- https://github.com/nightly-labs/openbot
---

# OpenBot：多 Agent 本地优先桌面工作区

## 项目要点

OpenBot 是一个多 Agent 桌面工作区，解决的是在同一项目里并行使用不同编码 Agent、查看进度并交换产物的问题。它为 Codex App Server、Claude Code、Grok CLI 和通过 ACP 接入的 OpenCode、Gemini、Cursor CLI、Cline 管理独立工作区与会话，并提供消息队列、Agent 间消息、文件传递、内置浏览器和可选 Computer Use。[README](https://github.com/nightly-labs/openbot/blob/ac99196e66fe8f9d426433aa5e79d6e999d1c818/README.md)

使用时创建工作区并连接 Agent 或模型服务，把任务分给对应会话，再通过消息、文件和浏览器检查各自结果；本机模型服务的接入与支持平台见下文。

项目支持自定义 OpenAI-compatible endpoint、自定义 ACP Agent，并能探测本机 Ollama、LM Studio 等模型服务。此处说明的是接入入口；模型推理和显卡加速由所连接的服务及其后端决定，仓库没有验证 RX 9070 或其他 AMD GPU 的推理表现。[README](https://github.com/nightly-labs/openbot/blob/ac99196e66fe8f9d426433aa5e79d6e999d1c818/README.md)

README 列出的桌面平台为 macOS 13+、Windows 10+ x64，以及 x64/arm64 Linux AppImage；另提供自托管服务器和浏览器客户端部署方式。[README](https://github.com/nightly-labs/openbot/blob/ac99196e66fe8f9d426433aa5e79d6e999d1c818/README.md)

## 限制

仓库将当前版本标为开发预览。README 和安全策略说明 Agent 默认以 `danger-full-access` 与 `approvalPolicy: never` 运行，可访问本机文件、执行命令、访问网络并控制内置浏览器。项目文档建议仅运行可信 Agent 和任务，并在使用前审阅安全说明。[Security policy](https://github.com/nightly-labs/openbot/blob/ac99196e66fe8f9d426433aa5e79d6e999d1c818/SECURITY.md)

项目称工作区、会话和附件保存在运行 OpenBot 的设备上，但调用的 Codex、Claude、Grok 等供应商仍接收相应请求；浏览网页和安装的插件也可能访问网络。应按实际 Agent 与插件核对数据流，不能把 local-first 理解为完全离线。[Privacy](https://github.com/nightly-labs/openbot/blob/ac99196e66fe8f9d426433aa5e79d6e999d1c818/PRIVACY.md) [README](https://github.com/nightly-labs/openbot/blob/ac99196e66fe8f9d426433aa5e79d6e999d1c818/README.md)

根目录许可证为 PolyForm Noncommercial 1.0.0；用于商业目的前需取得适当授权。[LICENSE](https://github.com/nightly-labs/openbot/blob/ac99196e66fe8f9d426433aa5e79d6e999d1c818/LICENSE)

本机未安装或运行 OpenBot，也未测试它连接本地模型服务时的 GPU 使用情况。

## 判断

OpenBot 可作为本地模型服务和多家 Agent CLI 的协作界面。若用于 RX 9070，关键在于配置的 Ollama、LM Studio 或其他兼容服务是否能在该操作系统上调用 AMD GPU；OpenBot 的兼容性列表不能替代模型后端的硬件验证。此判断基于 README 所述的本地服务接入方式，未做设备实测。

## 来源

- Repository: https://github.com/nightly-labs/openbot
- Discovery URL: https://github.com/nightly-labs/openbot
- Capture record: `tools/2026-10-29-123320.md`
- Archived code: `storage/repositories/nightly-labs/openbot/mirror.git`
- Commit: `ac99196e66fe8f9d426433aa5e79d6e999d1c818`
- README: https://github.com/nightly-labs/openbot/blob/ac99196e66fe8f9d426433aa5e79d6e999d1c818/README.md
- License: https://github.com/nightly-labs/openbot/blob/ac99196e66fe8f9d426433aa5e79d6e999d1c818/LICENSE
- Security: https://github.com/nightly-labs/openbot/blob/ac99196e66fe8f9d426433aa5e79d6e999d1c818/SECURITY.md
- Privacy: https://github.com/nightly-labs/openbot/blob/ac99196e66fe8f9d426433aa5e79d6e999d1c818/PRIVACY.md
- Archive manifest: `storage/repositories/nightly-labs/openbot/versions/ac99196e66fe8f9d426433aa5e79d6e999d1c818/manifest.json`
- Checked: 2026-11-02; manifest reports complete with no submodules or LFS objects. The 280,747,631-byte mirror was reduced to a 63,440,738-byte shallow snapshot containing only the fixed commit.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:nightly-labs/openbot", "label": "OpenBot", "type": "project"},
    {"id": "capability:multi-agent-workspace", "label": "多 Agent 工作区与协作", "type": "capability"},
    {"id": "capability:local-model-service-connection", "label": "本地模型服务接入", "type": "capability"},
    {"id": "state:development-preview", "label": "开发预览", "type": "state"},
    {"id": "license:polyform-noncommercial-1.0.0", "label": "PolyForm Noncommercial 1.0.0", "type": "license"}
  ],
  "edges": [
    {"source": "project:nightly-labs/openbot", "target": "capability:multi-agent-workspace", "relation": "README 描述独立 Agent 工作区、消息队列与协作功能", "status": "source_claim", "evidence": "https://github.com/nightly-labs/openbot/blob/ac99196e66fe8f9d426433aa5e79d6e999d1c818/README.md"},
    {"source": "project:nightly-labs/openbot", "target": "capability:local-model-service-connection", "relation": "README 列出 Ollama、LM Studio 探测及自定义 OpenAI-compatible endpoint", "status": "source_claim", "evidence": "https://github.com/nightly-labs/openbot/blob/ac99196e66fe8f9d426433aa5e79d6e999d1c818/README.md"},
    {"source": "project:nightly-labs/openbot", "target": "state:development-preview", "relation": "README 将项目标为开发预览并说明 Agent 默认使用高权限策略", "status": "source_claim", "evidence": "https://github.com/nightly-labs/openbot/blob/ac99196e66fe8f9d426433aa5e79d6e999d1c818/README.md"},
    {"source": "project:nightly-labs/openbot", "target": "license:polyform-noncommercial-1.0.0", "relation": "固定版本根 LICENSE 采用 PolyForm Noncommercial 1.0.0", "status": "verified", "evidence": "https://github.com/nightly-labs/openbot/blob/ac99196e66fe8f9d426433aa5e79d6e999d1c818/LICENSE"}
  ]
}
```
