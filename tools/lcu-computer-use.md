---
type: github
status: processed
created: 2026-10-23
record_kind: knowledge_card
card_id: lcu-computer-use
subcategory: 开发与设计参考
graph_include: true
summary: "LCU 将 ChatGPT 桌面应用提供的 Computer Use 运行时接入 Pi、Codex CLI、Claude Code 等 agent harness；不需要 Codex 登录认证。"
key_points:
- "适配器覆盖 Pi、Codex CLI 和 Claude Code，其他部分集成仍属实验状态。"
- "Windows 11 x64 仍标为候选平台；Mac 和 Linux 还需满足各自系统及权限要求，兼容性待项目验证。"
repositories:
- https://github.com/amontlabs/lcu
archive_manifests:
- storage/repositories/amontlabs/lcu/versions/99d0759a7610e38251037759a69fcdbef816a8c2/manifest.json
discovery_urls:
- https://github.com/amontlabs/lcu
---

# LCU：把 Computer Use 接入不同 Agent Harness

## 项目要点

LCU 是连接不同 Agent Harness 与 ChatGPT 桌面应用 Computer Use 运行时的适配层，让原本不直接支持该运行时的 Agent 也能发出桌面操作。接入后 Agent 可读取窗口、点击、输入和截图，并按需操作浏览器；使用仍依赖官方桌面应用，具体适配成熟度见下文。

LCU 让 Pi、Codex CLI、Claude Code 等 harness 调用 ChatGPT 桌面应用提供的 Computer Use 运行时。仍需安装官方 ChatGPT 桌面应用；LCU 不需要 Codex 身份认证。[项目文档](https://github.com/amontlabs/lcu/blob/99d0759a7610e38251037759a69fcdbef816a8c2/README.md#L6-L18)

项目包含 Pi、Codex CLI 和 Claude Code 适配器；Oh My Pi、Hermes 和 DeepSeek Harness 等集成标为实验性。桌面窗口操作包括读取窗口、点击、输入和截图；启用 Chrome 扩展后可操作浏览器标签，并按站点请求批准。[项目文档](https://github.com/amontlabs/lcu/blob/99d0759a7610e38251037759a69fcdbef816a8c2/README.md#L25-L29)

平台要求因系统而异：Linux 需兼容 Ubuntu 24.04 的 glibc、活动 X11 桌面和 D-Bus；Apple Silicon macOS 需授权辅助功能与屏幕录制；Windows 11 x64 仍是候选平台。安装包应从对应版本获取并核对 SHA256。[平台要求](https://github.com/amontlabs/lcu/blob/99d0759a7610e38251037759a69fcdbef816a8c2/README.md#L75-L93)

## 核实结果

- LCU 使用 MIT 许可；OpenAI 桌面应用及其说明沿用各自条款。[项目文档](https://github.com/amontlabs/lcu/blob/99d0759a7610e38251037759a69fcdbef816a8c2/README.md#L120-L124)

## 判断

LCU 让多种 Agent 客户端复用桌面应用的 Computer Use 运行时。Windows 11 x64 仍处候选状态，不能仅凭安装成功推断完整支持。

## 限制

- 尚未安装或验收 LCU。
- README 指向单独的验证状态文件；其他适配器的验证记录尚未逐项复核。


## 相关项目

- 可与桌面 Agent、浏览器自动化及 Codex CLI 工具链资料关联；目前没有找到适合补入的现有正式卡片。

## 来源

- Repository: https://github.com/amontlabs/lcu
- Discovery URL: https://github.com/amontlabs/lcu
- Capture records: `tools/2026-10-20-123742.md`, `tools/2026-10-23-013819.md`
- Archived code: `storage/repositories/amontlabs/lcu/mirror.git`
- Captured commit: `99d0759a7610e38251037759a69fcdbef816a8c2`
- README: https://github.com/amontlabs/lcu/blob/99d0759a7610e38251037759a69fcdbef816a8c2/README.md
- Checked: 2026-10-23
- Access: 已访问
