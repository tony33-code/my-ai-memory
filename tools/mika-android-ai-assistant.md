---
type: github
status: processed
created: 2026-11-02
record_kind: knowledge_card
card_id: mika-android-ai-assistant
subcategory: AI 助手与自动化
graph_include: true
summary: Mika 是运行于 Android 手机上的 AI 助理，可在后台屏幕操作 App 和网页，并连接云端或自托管模型服务。
key_points:
- README 列出 Android 11+ 用于聊天、浏览器和文件，Android 12+ 可操作手机 App，推荐 Android 14+。
- 默认询问模式仅对花钱动作先询问；发送消息、发帖、提交表单、删除和改设置可直接执行。
- README 声称没有 Mika 服务器、对话和运行记录保存在本机；本次未在 Android 设备实测。
repositories:
- https://github.com/wangzan101/mika
archive_manifests:
- storage/repositories/wangzan101/mika/versions/ebb0e44750d80aabb6b642c69908825d6b1a8107/manifest.json
- storage/repositories/wangzan101/mika/versions/8d97468a75917a7966792dc486a5632971f26e7e/manifest.json
discovery_urls:
- https://github.com/wangzan101/mika
- https://x.com/wangzan101/status/2115957353648664966?s=12
---

# Mika：Android 后台屏幕 AI 助理

## 项目要点

固定提交 README 将 Mika 描述为 Android 手机上运行的 AI 助理：通过独立后台屏观察并操作第三方 App，用户可继续使用主屏；它也提供内置浏览器、定时任务、对话记忆、文件处理和 Linux 沙箱等功能。README 提供悬浮胶囊、语音输入以及电脑端通过 CLI、Skill 或 MCP 派发任务的入口。这些均为仓库自述，本次未安装 App 或操作真实设备。

README 列出 Android 11+ 用于聊天、浏览器和文件；Android 12+ 支持 App 操作，并推荐 Android 14+。执行 App 配对需要无线调试，单纯聊天、上网和处理文件可以跳过。

Mika 不自带模型。README 列出可配置的自托管服务（如 Ollama、LM Studio），以及多个云服务商和账号登录选项。是否使用手机或服务端 GPU 取决于模型服务与驱动，当前提交没有提供 AMD/ROCm 或 RX 9070 的独立兼容验证。

## 隐私与操作边界

README 声称 Mika 没有自有服务器，对话、运行记录与加密保存的 API Key 留在手机；模型请求会发送给用户配置的服务商。这些是项目声明，本次未检查网络流量。

默认询问模式只会在下单、付款等花钱步骤前询问；发送消息、发帖、提交表单、删除和修改设置等动作会直接执行。自主模式下消费动作也可能不预先询问。使用自动化前应按项目模式说明检查权限和任务范围。

## 来源

- Repository: https://github.com/wangzan101/Mika
- Discovery URLs: https://github.com/wangzan101/mika; https://x.com/wangzan101/status/2115957353648664966?s=12
- Capture records: `tools/2026-10-31-124556.md`; `tools/2026-10-31-234709.md`
- Archived code: `storage/repositories/wangzan101/mika/mirror.git`
- Previous commit: `ebb0e44750d80aabb6b642c69908825d6b1a8107`
- Current commit: `8d97468a75917a7966792dc486a5632971f26e7e`
- README: https://github.com/wangzan101/Mika/blob/8d97468a75917a7966792dc486a5632971f26e7e/docs/readme/README.zh-CN.md
- Modes: https://github.com/wangzan101/Mika/blob/8d97468a75917a7966792dc486a5632971f26e7e/docs/modes.md
- Models: https://github.com/wangzan101/Mika/blob/8d97468a75917a7966792dc486a5632971f26e7e/docs/models.md
- License: https://github.com/wangzan101/Mika/blob/8d97468a75917a7966792dc486a5632971f26e7e/LICENSE
- Archive manifests: `storage/repositories/wangzan101/mika/versions/ebb0e44750d80aabb6b642c69908825d6b1a8107/manifest.json`; `storage/repositories/wangzan101/mika/versions/8d97468a75917a7966792dc486a5632971f26e7e/manifest.json`
- Checked: 2026-11-05; the newer manifest reports a complete archive with no warnings, submodules, or LFS pointers.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:wangzan101/mika","label":"Mika","type":"project"},{"id":"capability:background-screen-app-automation","label":"Android 后台屏操作 App 与网页","type":"capability"},{"id":"capability:local-model-service-connection","label":"本地模型服务接入","type":"capability"},{"id":"risk:limited-confirmation-mode","label":"有限确认模式","type":"risk"},{"id":"license:apache-2.0","label":"Apache-2.0","type":"license"}],"edges":[{"source":"project:wangzan101/mika","target":"capability:background-screen-app-automation","relation":"README 描述使用后台屏幕操作手机 App 并提供内置浏览器","status":"source_claim","evidence":"https://github.com/wangzan101/Mika/blob/8d97468a75917a7966792dc486a5632971f26e7e/docs/readme/README.zh-CN.md"},{"source":"project:wangzan101/mika","target":"capability:local-model-service-connection","relation":"README 列出 Ollama、LM Studio 等服务端和云模型服务","status":"source_claim","evidence":"https://github.com/wangzan101/Mika/blob/8d97468a75917a7966792dc486a5632971f26e7e/docs/readme/README.zh-CN.md"},{"source":"project:wangzan101/mika","target":"risk:limited-confirmation-mode","relation":"README 说明默认模式仅对付款类动作先询问","status":"source_claim","evidence":"https://github.com/wangzan101/Mika/blob/8d97468a75917a7966792dc486a5632971f26e7e/docs/modes.md"},{"source":"project:wangzan101/mika","target":"license:apache-2.0","relation":"固定版本根目录许可证采用 Apache-2.0","status":"verified","evidence":"https://github.com/wangzan101/Mika/blob/8d97468a75917a7966792dc486a5632971f26e7e/LICENSE"}]}
```
