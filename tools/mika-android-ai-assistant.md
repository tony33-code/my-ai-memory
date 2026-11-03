---
type: github
status: processed
created: 2026-11-02
record_kind: knowledge_card
card_id: mika-android-ai-assistant
subcategory: AI 助手与自动化
graph_include: true
summary: Mika 是 Android 手机上运行的 AI 助理，可通过后台屏幕操作 App 和网页；模型由用户配置，支持连接局域网中的自托管服务。
key_points:
- 项目文档列出 Android 11+ 用于聊天、浏览器和文件，Android 12+ 可操作手机 App，并推荐 Android 14+。
- 可配置 Ollama、LM Studio 等本地模型服务；GPU 是否可用取决于服务端及其驱动，项目没有验证 AMD/ROCm 或 RX 9070。
- 默认询问模式仅对消费金额相关动作询问；发送消息、提交表单、删除和改设置等操作会直接执行。
- 固定版本根目录采用 Apache-2.0；项目仍处于 Beta，第三方组件另有各自许可。
repositories:
- https://github.com/wangzan101/mika
archive_manifests:
- storage/repositories/wangzan101/mika/versions/ebb0e44750d80aabb6b642c69908825d6b1a8107/manifest.json
discovery_urls:
- https://github.com/wangzan101/mika
---

# Mika：Android 后台屏幕 AI 助理

## 项目要点

Mika 是一个运行在 Android 手机上的 AI 助理，重点是让模型通过后台屏幕操作手机 App 和网页，而不只在聊天框里给出文字建议。项目还把定时任务、对话记忆、文件处理和 Android 本机 Linux 沙箱放进同一客户端；其定位更接近可执行手机任务的助手，模型则由用户另行连接。[简体中文 README](https://github.com/wangzan101/Mika/blob/ebb0e44750d80aabb6b642c69908825d6b1a8107/README.zh-CN.md)

使用时配置模型服务，并按需完成无线调试配对；随后用自然语言描述手机或网页任务，由助手执行并返回操作结果。权限和确认行为见下文项目说明。

Mika 不自带模型。模型文档支持填写自定义服务端地址，并列出 Ollama、LM Studio 等在电脑或局域网运行的服务；手机与服务端可处在同一 Wi-Fi 网络中。对 RX 9070 设备来说，可以把 Mika 当作 Android 客户端，尝试连接该电脑上运行的模型服务；实际是否调用 AMD GPU 取决于服务端、操作系统、驱动和模型后端，仓库没有 Radeon、ROCm 或 RX 9070 兼容性证据。[模型配置文档](https://github.com/wangzan101/Mika/blob/ebb0e44750d80aabb6b642c69908825d6b1a8107/docs/models.md)

项目文档给出的系统要求为：Android 11 及以上用于聊天、上网和文件功能；Android 12 及以上可操作手机 App，并推荐 Android 14 及以上。操作手机 App 前需按设置向导配对无线调试；只使用聊天、浏览器和文件功能可跳过配对。[简体中文 README](https://github.com/wangzan101/Mika/blob/ebb0e44750d80aabb6b642c69908825d6b1a8107/README.zh-CN.md)

## 限制

项目仍标注为早期 Beta；免责声明称目前主要在一台 Android 14 手机上测试，其他设备可能存在未遇到的问题。自动化操作第三方 App 或网站可能违反其用户协议，使用风险由用户承担。[免责声明](https://github.com/wangzan101/Mika/blob/ebb0e44750d80aabb6b642c69908825d6b1a8107/docs/disclaimer.md)

默认询问模式并不代表每次操作都会确认：文档说明它只会在下单、提交订单或确认应付金额等消费步骤前询问；发送消息、发帖、提交表单、删除及改设置会直接执行。自主模式下连消费步骤也不预先询问。启用前应结合任务检查操作范围和结果。[询问与自主](https://github.com/wangzan101/Mika/blob/ebb0e44750d80aabb6b642c69908825d6b1a8107/docs/modes.md)

根目录许可证为 Apache-2.0；第三方组件许可证另见项目的第三方声明。[LICENSE](https://github.com/wangzan101/Mika/blob/ebb0e44750d80aabb6b642c69908825d6b1a8107/LICENSE) [第三方组件说明](https://github.com/wangzan101/Mika/blob/ebb0e44750d80aabb6b642c69908825d6b1a8107/docs/disclaimer.md)

未在本机 Android 设备上安装 Mika，也未测试其连接本地模型服务或调用 Radeon GPU。

## 来源

- Repository: https://github.com/wangzan101/Mika
- Discovery URL: https://github.com/wangzan101/mika
- Capture record: `tools/2026-10-31-124556.md`
- Archived code: `storage/repositories/wangzan101/mika/mirror.git`
- Commit: `ebb0e44750d80aabb6b642c69908825d6b1a8107` (tag `v0.1.33`)
- README: https://github.com/wangzan101/Mika/blob/ebb0e44750d80aabb6b642c69908825d6b1a8107/README.zh-CN.md
- Models: https://github.com/wangzan101/Mika/blob/ebb0e44750d80aabb6b642c69908825d6b1a8107/docs/models.md
- Modes: https://github.com/wangzan101/Mika/blob/ebb0e44750d80aabb6b642c69908825d6b1a8107/docs/modes.md
- License: https://github.com/wangzan101/Mika/blob/ebb0e44750d80aabb6b642c69908825d6b1a8107/LICENSE
- Archive manifest: `storage/repositories/wangzan101/mika/versions/ebb0e44750d80aabb6b642c69908825d6b1a8107/manifest.json`
- Checked: 2026-11-02; archive is complete with no warnings, submodules, or LFS pointers. Full mirror size is 92,729,728 bytes, below the 100,000,000-byte threshold, so full Git history is retained.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:wangzan101/mika", "label": "Mika", "type": "project"},
    {"id": "capability:background-screen-app-automation", "label": "Android 后台屏操作 App 与网页", "type": "capability"},
    {"id": "capability:local-model-service-connection", "label": "本地模型服务接入", "type": "capability"},
    {"id": "state:beta", "label": "Beta", "type": "state"},
    {"id": "license:apache-2.0", "label": "Apache-2.0", "type": "license"}
  ],
  "edges": [
    {"source": "project:wangzan101/mika", "target": "capability:background-screen-app-automation", "relation": "README 描述 Mika 通过独立后台屏操作手机 App，并提供内置浏览器", "status": "source_claim", "evidence": "https://github.com/wangzan101/Mika/blob/ebb0e44750d80aabb6b642c69908825d6b1a8107/README.zh-CN.md"},
    {"source": "project:wangzan101/mika", "target": "capability:local-model-service-connection", "relation": "模型文档说明可配置局域网内的 Ollama、LM Studio 等自托管服务", "status": "source_claim", "evidence": "https://github.com/wangzan101/Mika/blob/ebb0e44750d80aabb6b642c69908825d6b1a8107/docs/models.md"},
    {"source": "project:wangzan101/mika", "target": "state:beta", "relation": "免责声明将项目标为早期 Beta", "status": "source_claim", "evidence": "https://github.com/wangzan101/Mika/blob/ebb0e44750d80aabb6b642c69908825d6b1a8107/docs/disclaimer.md"},
    {"source": "project:wangzan101/mika", "target": "license:apache-2.0", "relation": "固定版本根目录 LICENSE 采用 Apache License 2.0", "status": "verified", "evidence": "https://github.com/wangzan101/Mika/blob/ebb0e44750d80aabb6b642c69908825d6b1a8107/LICENSE"}
  ]
}
```
