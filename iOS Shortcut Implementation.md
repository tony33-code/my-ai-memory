# iOS Shortcut Implementation：AI Inbox 采集入口

## 目标

在 iPhone 的共享表单中提供 **AI Inbox**，将 X、GitHub、Safari 等应用分享出的链接保存到 GitHub 私有仓库。

```text
分享链接
  → AI Inbox
  → GitHub Contents API
  → inbox/YYYY-MM-DD-HHmmss-source-slug.md
```

## 当前状态

- GitHub 私有仓库已建立：[tony33-code/my-ai-memory](https://github.com/tony33-code/my-ai-memory)。
- 本文件和 [docs/ios-shortcut-setup.md](docs/ios-shortcut-setup.md) 是设计与设置说明。
- 快捷指令尚需用户在 iPhone 上创建；Fine-grained token 由用户在自己的 GitHub 账户中创建并保管。
- 未在设备上运行端到端验收之前，手机采集链路状态应标为“待验证”。

## V1 支持范围

- 输入：URL 和 Safari 网页；从分享输入中提取 URL。
- 来源类型：GitHub 为 `github`，X/Twitter 为 `x`，其他网站为 `web`。
- 保存内容：Front Matter、标题、来源、原始 URL、捕获说明和待分析备注。
- 写入：调用 GitHub Contents API 的 `PUT /repos/{owner}/{repo}/contents/{path}` 创建 Markdown 文件，GitHub 为此次文件写入生成 commit。
- 不抓取网页正文或 X 推文，不自动摘要或分类，不保存图片和截图。

## 数据字段

```yaml
---
type: github
status: inbox
created: 2026-10-14
---
```

后续正文包括标题、来源、URL、`Captured Content` 和 `Notes`。时间戳写在文件名中，Front Matter 的 `created` 使用本地日期。

## Token 与安全

创建 Fine-grained personal access token 时，只允许访问 `my-ai-memory`，并赋予 **Contents: Read and write**。不需要 Admin、Delete 或 Workflows 权限。

快捷指令通过 `Authorization: Bearer <token>` 请求头认证。Token 是个人秘密：不要写入仓库、提交、截图或分享含 token 的快捷指令；若泄露，立即撤销并重新创建。

## 设置和验收

按 [iOS 快捷指令设置说明](docs/ios-shortcut-setup.md) 创建快捷指令。验收至少包括：

1. 从 Safari 分享普通网页并保存成功。
2. 从 GitHub 分享仓库链接并保存成功。
3. 检查 `inbox/` 下生成的 Markdown，确认来源类型、日期、原始 URL 和文件名正确。
4. 确认 API 返回失败时快捷指令能显示错误，且不会误报成功。

## 后续增强

仅在 V1 稳定后再考虑自动读取标题、获取网页或推文正文、快速备注、图片保存和 AI 摘要。上述能力不属于当前实现。
