---
type: github
status: processed
created: 2026-11-05
record_kind: knowledge_card
card_id: openmausbot
subcategory: 桌面 Agent
graph_include: true
summary: OpenMausBot 将 Claude、Codex、Grok 等本机 CLI agent 接入桌面工作台，并用连接器、权限和触发器组织任务。
key_points:
- README 列出 macOS、Windows 与 Ubuntu 24.04；Ubuntu 支持仍标为 beta，Wayland 主机控制未启用。
- API 密钥写入本地 config.json；项目虽提供权限控制，仍需保护该配置文件。
- 仓库声明 Apache-2.0，但 enterprise/ 目录采用 source-available 许可。
repositories:
- https://github.com/milind-soni/OpenMausBot
- https://github.com/milind-soni/openmausbot
archive_manifests:
- storage/repositories/milind-soni/openmausbot/versions/57ea54add9cfe1dbffbd64b375b9d78f5989be63/manifest.json
discovery_urls:
- https://github.com/milind-soni/OpenMausBot
---

# OpenMausBot：桌面多 Agent 工作台

## 项目要点

固定版本 README 将 OpenMausBot 描述为本地优先的桌面工作台，可调用 Claude、Codex、Grok 等 CLI agent，并连接 Boat、Composio 等外部工具。README 列出的能力包括项目级权限、计划任务与事件触发、MCP 服务端，以及通过桌面端编排多个 agent。README 也提供配置 API 密钥、连接器和触发器的操作说明。

## 限制

README 列出 macOS、Windows 与 Ubuntu 24.04；Ubuntu 仍标为 beta，Wayland 环境下的主机控制关闭，手机端托管尚在开发。配置示例将密钥存入 config.json，因此本地配置文件应按凭据处理。Boat 与 Composio 会引入第三方服务；README 提到 Boat 试用期后可能收费。项目功能和平台状态均为仓库自述，本次未安装或运行。

## 许可

README 声明主体代码使用 Apache-2.0；enterprise/ 目录另有 source-available 许可，使用前需按该目录条款核对。

## 来源

- Repository: https://github.com/milind-soni/OpenMausBot
- Discovery URL: https://github.com/milind-soni/OpenMausBot
- Capture record: `llm/2026-11-01-150914.md`
- Archived code: `storage/repositories/milind-soni/openmausbot/mirror.git`
- Commit: `57ea54add9cfe1dbffbd64b375b9d78f5989be63`
- README: https://github.com/milind-soni/OpenMausBot/blob/57ea54add9cfe1dbffbd64b375b9d78f5989be63/README.md
- Archive manifest: `storage/repositories/milind-soni/openmausbot/versions/57ea54add9cfe1dbffbd64b375b9d78f5989be63/manifest.json`
- Checked: 2026-11-05; manifest reports a complete fixed-commit archive. The original mirror exceeded 100 MB, so only this commit snapshot is retained; Git history is not retained.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:milind-soni/openmausbot","label":"OpenMausBot","type":"project"},{"id":"capability:desktop-agent-orchestration","label":"桌面 Agent 编排","type":"capability"},{"id":"integration:boat-composio","label":"Boat 与 Composio","type":"integration"}],"edges":[{"source":"project:milind-soni/openmausbot","target":"capability:desktop-agent-orchestration","relation":"README 将其描述为管理本机 CLI agent、权限和触发器的桌面工作台","status":"source_claim","evidence":"https://github.com/milind-soni/OpenMausBot/blob/57ea54add9cfe1dbffbd64b375b9d78f5989be63/README.md"},{"source":"project:milind-soni/openmausbot","target":"integration:boat-composio","relation":"README 列出 Boat 和 Composio 连接器","status":"source_claim","evidence":"https://github.com/milind-soni/OpenMausBot/blob/57ea54add9cfe1dbffbd64b375b9d78f5989be63/README.md"}]}
```
