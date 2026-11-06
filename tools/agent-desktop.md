---
type: github
status: processed
created: 2026-11-01
record_kind: knowledge_card
card_id: agent-desktop
subcategory: 开发与设计参考
graph_include: true
summary: agent-desktop 将 macOS、Windows 与 Linux 桌面应用的无障碍树转成 AI agent 可核对的观察与操作接口。
key_points:
- 操作使用快照内引用；界面变化后引用可能过期或产生歧义，需重新观察。
- 提供 CLI、stdio MCP 与 C FFI；平台适配层调用各系统原生无障碍 API。
- 快照、剪贴板、截图和命令输出可能含隐私内容，项目提醒避免公开上传原始调试数据。
repositories:
- https://github.com/vercel-labs/agent-desktop
archive_manifests:
- storage/repositories/vercel-labs/agent-desktop/versions/53e072dc6e2024e29d80b31b58065aa36be1900f/manifest.json
discovery_urls:
- https://github.com/vercel-labs/agent-desktop
---

# agent-desktop：桌面辅助功能自动化

## 交互方式

固定 commit 的 README 描述了一个“观察—操作—再观察”的调用循环：快照把应用控件表示为带角色、名称和可用动作的树，每个可操作元素带有本次快照的引用；调用方把引用传给点击、输入等命令，再读取新快照核对结果。引用包含快照 ID，旧引用会被拒绝；项目列出 `STALE_REF` 和 `AMBIGUOUS_TARGET` 错误，并建议界面变化后重新取快照。

调用方可以使用命令行，也可以在进程内调用 C 库；另有 stdio MCP 入口将命令暴露为 MCP 工具。项目不内置语言模型，决策循环由调用它的 agent 承担。默认操作不移动鼠标或改变焦点；显式使用 `--headed` 才进行物理输入。

平台适配层按目标操作系统构建：macOS 使用 AX API，Windows 使用 UI Automation，Linux 使用 AT-SPI。README 列出的最低环境为 macOS 13、Windows 10 1809、Ubuntu 24.04；Linux 文档覆盖 x86_64 与 aarch64。各平台可用动作和需要 headed 模式的能力不同，应按对应平台文档确认。

## 限制

README 提醒快照、剪贴板读取、截图、命令输出和调试文件可能包含桌面私密信息。仓库给出的功能与平台声明来自项目文档；本次未安装、运行或独立测试该工具。

## 来源

- Repository: https://github.com/vercel-labs/agent-desktop
- Discovery URL: https://github.com/vercel-labs/agent-desktop
- Capture record: `tools/2026-11-01-150828.md`
- Archived code: `storage/repositories/vercel-labs/agent-desktop/mirror.git`
- Commit: `53e072dc6e2024e29d80b31b58065aa36be1900f`
- README: https://github.com/vercel-labs/agent-desktop/blob/53e072dc6e2024e29d80b31b58065aa36be1900f/README.md
- License declared by README: Apache-2.0
- Archive manifest: `storage/repositories/vercel-labs/agent-desktop/versions/53e072dc6e2024e29d80b31b58065aa36be1900f/manifest.json`
- Checked: 2026-11-05; manifest reports a complete archive with no submodules or warnings.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:vercel-labs/agent-desktop","label":"agent-desktop","type":"project"},{"id":"capability:desktop-accessibility-automation","label":"桌面无障碍树自动化","type":"capability"},{"id":"interface:stdio-mcp","label":"stdio MCP","type":"interface"}],"edges":[{"source":"project:vercel-labs/agent-desktop","target":"capability:desktop-accessibility-automation","relation":"README 描述以无障碍树读取桌面应用并通过快照引用执行操作","status":"source_claim","evidence":"https://github.com/vercel-labs/agent-desktop/blob/53e072dc6e2024e29d80b31b58065aa36be1900f/README.md"},{"source":"project:vercel-labs/agent-desktop","target":"interface:stdio-mcp","relation":"README 列出将 CLI 命令通过 stdio 暴露为 MCP 工具的入口","status":"source_claim","evidence":"https://github.com/vercel-labs/agent-desktop/blob/53e072dc6e2024e29d80b31b58065aa36be1900f/README.md"}]}
```
