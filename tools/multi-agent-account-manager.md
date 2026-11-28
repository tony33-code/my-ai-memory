---
type: github
status: processed
created: 2026-11-28
record_kind: knowledge_card
card_id: multi-agent-account-manager
subcategory: 产品使用与订阅经验
graph_include: true
summary: 叠号为 Muse、Hark 及外部 Agent 提供跨平台多账号隔离，并在桌面端支持多 Agent 群聊协作。
key_points:
- README 列出 macOS、Windows、Android 和 iOS，并分别采用平台原生的独立会话存储。
- 桌面群聊支持并行讨论、评审流和 A2A 接力；移动端不提供该群聊功能。
- Android 隔离依赖 WebView MULTI_PROFILE；iOS 安装包未签名，要求 iOS 17+ 并自行签名。
repositories:
- https://github.com/ldjx7/multi-agent-account-manager
archive_manifests:
- storage/repositories/ldjx7/multi-agent-account-manager/versions/8033a7e56bf9bf513878e4240aaa4045fa7fbb02/manifest.json
discovery_urls:
- https://github.com/ldjx7/multi-agent-account-manager
---

# 叠号（Multi-Agent Account Manager）

## 项目要点

固定版本 README 将叠号描述为一款 Tauri 2 AI 助手账号管理应用：为 Muse、Hark 等服务创建独立会话，并支持快速切换。README 列出的隔离方式为 macOS/iOS 的独立 WKWebsiteDataStore、Windows 的 WebView2 UserDataFolder，以及 Android WebView MULTI_PROFILE。

桌面版可把 Muse、Hark、OpenAI 兼容 API 和本地 CLI Agent 放入群聊，支持并行讨论、评审流、A2A 接力、成员点名和共享上下文。四端还提供局域网传输、可选中转、WebDAV 同步与加密备份。

## 使用条件

- 多 Agent 群聊为桌面功能。
- README 标注 iOS 17+，并说明 IPA 未签名，需自行签名安装；Android 多账号隔离要求系统 WebView 支持 MULTI_PROFILE。
- README 给出的本地开发条件为 Node.js 22+、Rust 1.85+；Android 构建还需 SDK/NDK，iOS 构建需 macOS 与 Xcode。

仓库在该固定版本包含 Apache-2.0 许可文件。此处核对了代码归档、README 与 LICENSE，未构建或运行应用。

## 来源

- Repository: https://github.com/ldjx7/multi-agent-account-manager
- Discovery URL: https://github.com/ldjx7/multi-agent-account-manager
- Capture record: `tools/2026-11-27-112617.md`
- Archived code: `storage/repositories/ldjx7/multi-agent-account-manager/`
- Commit: `8033a7e56bf9bf513878e4240aaa4045fa7fbb02`
- README: https://github.com/ldjx7/multi-agent-account-manager/blob/8033a7e56bf9bf513878e4240aaa4045fa7fbb02/README.md
- License: https://github.com/ldjx7/multi-agent-account-manager/blob/8033a7e56bf9bf513878e4240aaa4045fa7fbb02/LICENSE
- Checked: 2026-11-28

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:ldjx7/multi-agent-account-manager", "label": "叠号（Multi-Agent Account Manager）", "type": "project"},
    {"id": "capability:account-session-isolation", "label": "多账号会话隔离", "type": "capability"},
    {"id": "capability:desktop-agent-group-chat", "label": "桌面端多 Agent 群聊", "type": "capability"},
    {"id": "platform:android", "label": "Android WebView", "type": "platform"},
    {"id": "license:apache-2.0", "label": "Apache-2.0", "type": "license"}
  ],
  "edges": [
    {"source": "project:ldjx7/multi-agent-account-manager", "target": "capability:account-session-isolation", "relation": "README 描述按平台使用独立会话存储", "status": "source_claim", "evidence": "https://github.com/ldjx7/multi-agent-account-manager/blob/8033a7e56bf9bf513878e4240aaa4045fa7fbb02/README.md"},
    {"source": "project:ldjx7/multi-agent-account-manager", "target": "capability:desktop-agent-group-chat", "relation": "README 列出并行讨论、评审流和 A2A 接力", "status": "source_claim", "evidence": "https://github.com/ldjx7/multi-agent-account-manager/blob/8033a7e56bf9bf513878e4240aaa4045fa7fbb02/README.md"},
    {"source": "project:ldjx7/multi-agent-account-manager", "target": "platform:android", "relation": "README 将多账号隔离依赖标为 WebView MULTI_PROFILE", "status": "source_claim", "evidence": "https://github.com/ldjx7/multi-agent-account-manager/blob/8033a7e56bf9bf513878e4240aaa4045fa7fbb02/README.md"},
    {"source": "project:ldjx7/multi-agent-account-manager", "target": "license:apache-2.0", "relation": "固定 commit 的 LICENSE 使用 Apache License 2.0", "status": "verified", "evidence": "https://github.com/ldjx7/multi-agent-account-manager/blob/8033a7e56bf9bf513878e4240aaa4045fa7fbb02/LICENSE"}
  ]
}
```
