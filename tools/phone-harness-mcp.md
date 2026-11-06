---
type: github
status: processed
created: 2026-11-05
record_kind: knowledge_card
card_id: phone-harness-mcp
subcategory: 开发与设计参考
graph_include: true
summary: Phone Harness MCP 为云端 iPhone 与 Android 模拟设备提供远程屏幕和交互工具，并通过 Streamable HTTP
  MCP 接入 Agent。
key_points:
- 服务依赖第三方云端设备，Android 按分钟计费，iPhone 需订阅；会话结束时未保存的设备状态会丢失。
- OAuth 需要 phone:drive 权限，或使用 bearer API key；工具未提供直接打开 URL 的操作。
- README 和本次均未进行真实设备端到端测试；项目声明 MIT。
repositories:
- https://github.com/phone-harness/mcp
archive_manifests:
- storage/repositories/phone-harness/mcp/versions/b0572ff90388c8e62e17fe08484a072eb594ccf6/manifest.json
discovery_urls:
- https://github.com/phone-harness/mcp
---

# Phone Harness MCP：云端手机交互接口

## 项目要点

固定版本 README 将该项目描述为托管的 Streamable HTTP MCP 服务，连接云端 iPhone 与 Android 模拟设备，供 Agent 查看屏幕并执行触控、键盘等交互。OAuth 授权需要 `phone:drive` 权限；项目也支持 bearer API key。

## 限制与费用

调用依赖第三方云端设备服务；README 区分 Android 按分钟使用和 iPhone 订阅，不在这里固定记录可能变动的价格。会话结束后，未保存的手机状态会丢失。工具列表没有直接打开 URL 的操作，自动化流程需要通过应用内可用界面完成导航。

上述能力和计费方式来自项目文档，本次没有连接云端设备或测试 MCP 会话。

## 许可

仓库声明 MIT 许可。

## 来源

- Repository: https://github.com/phone-harness/mcp
- Discovery URL: https://github.com/phone-harness/mcp
- Capture record: `tools/2026-11-04-090638.md`
- Archived code: `storage/repositories/phone-harness/mcp/mirror.git`
- Commit: `b0572ff90388c8e62e17fe08484a072eb594ccf6`
- README: https://github.com/phone-harness/mcp/blob/b0572ff90388c8e62e17fe08484a072eb594ccf6/README.md
- Archive manifest: `storage/repositories/phone-harness/mcp/versions/b0572ff90388c8e62e17fe08484a072eb594ccf6/manifest.json`
- Checked: 2026-11-05; manifest reports a complete fixed-commit archive.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:phone-harness/mcp","label":"Phone Harness MCP","type":"project"},{"id":"capability:cloud-phone-automation","label":"云端手机自动化","type":"capability"},{"id":"interface:streamable-http-mcp","label":"Streamable HTTP MCP","type":"interface"}],"edges":[{"source":"project:phone-harness/mcp","target":"capability:cloud-phone-automation","relation":"README 描述通过云端 iPhone 与 Android 设备执行屏幕交互","status":"source_claim","evidence":"https://github.com/phone-harness/mcp/blob/b0572ff90388c8e62e17fe08484a072eb594ccf6/README.md"},{"source":"project:phone-harness/mcp","target":"interface:streamable-http-mcp","relation":"README 将服务接口描述为 Streamable HTTP MCP","status":"source_claim","evidence":"https://github.com/phone-harness/mcp/blob/b0572ff90388c8e62e17fe08484a072eb594ccf6/README.md"}]}
```
