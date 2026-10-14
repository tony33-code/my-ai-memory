# iOS 快捷指令：AI Inbox 设置与验收

这份文档按已创建的仓库配置。V1 的快捷指令只把分享来的 URL 保存为 Markdown，不抓取网页正文或推文内容，也不自动摘要和分类。

> 当前状态：仓库已创建；快捷指令仍需在 iPhone 上创建并验收。Token 需要由仓库所有者在 GitHub 创建，不能由这份文档代替。

## 1. 准备仓库访问 token

打开 [GitHub Fine-grained token 设置](https://github.com/settings/personal-access-tokens/new)，新建 token：

1. **Resource owner**：`tony33-code`。
2. **Repository access**：选择 `Only select repositories`，只选 `my-ai-memory`。
3. **Repository permissions**：将 **Contents** 设为 **Read and write**。
4. 设置合适的过期时间并创建 token，创建后复制保存。

该 API 写入只需要 Contents 写权限；不要授予 Administration、Workflows 或其他不需要的权限。不要把 token 发给他人或提交到仓库。由于 token 会写在快捷指令的 Authorization 请求头中，不要分享或公开导出含此 token 的快捷指令；如果暴露，立即撤销并重新创建。

## 2. 创建快捷指令并打开共享表单

1. 在 iPhone 打开“快捷指令”，新建快捷指令，命名为 **AI Inbox**。
2. 打开快捷指令详情，开启 **在共享表单中显示**。
3. 输入类型仅选择 **URLs** 和 **Safari Web Pages**。不要选择“文本”；V1 不把任意文字当成网页链接保存。

Apple 说明：快捷指令从共享表单接收的内容会传入第一个动作；指定输入类型后，快捷指令只会出现在支持分享该类型内容的应用中。

## 3. 添加动作：取出 URL

按顺序添加动作：

1. 搜索并添加 **Get URLs from Input**（从输入中获取 URL），输入设为魔法变量 **Shortcut Input／快捷指令输入**。
2. 添加 **Get Item from List**（从列表中获取项目），选择第一项。
3. 将结果设为变量 `SharedURL`。

分享输入只能有一个网页链接。若第一步拿不到 URL，先确认快捷指令详情里已选择 URL 和 Safari 网页两种输入类型。

如果你的 iOS 版本没有显示 **Get URLs from Input**，可对 Safari 网页输入使用 **Get Details of Safari Web Page → URL**；如果分享来源直接提供 URL，则将 **Shortcut Input** 作为 `SharedURL` 使用。动作名称可能随系统语言显示为中文。

## 4. 提取来源、标题和文件名

1. 添加 **Get Component of URL**（获取 URL 的组件），输入 `SharedURL`，组件选择 **Host**，结果设为 `Host`。
2. 再添加一次 **Get Component of URL**，组件选择 **Path**；对 Path 使用 **Split Text**（分割文本），分隔符为 `/`，再用 **Get Item from List → Last Item** 取得末段。
3. 末段作为标题来源；如果 URL 没有路径，使用 `Host`。标题是从 URL 推断的便于识别的文本，不是网页标题。
4. 用 **Replace Text** 清理文件名 slug：查找 `[^A-Za-z0-9-]+`，替换成 `-`，并打开 **Regular Expression**；再用 **Change Case → lowercase**。若清理后为空，使用 `saved-link`。
5. 添加 **If** 判断来源：
   - Host 是 `github.com`，或以 `.github.com` 结尾：设置 `type=github`、`source=GitHub`。
   - 否则 Host 是 `x.com`、`twitter.com`，或分别以 `.x.com`、`.twitter.com` 结尾：设置 `type=x`、`source=X`。
   - 其他主机：设置 `type=web`、`source=Host`。

保留原始 URL 作为记录的权威来源；标题和 slug 即使不够美观，也可以之后手动调整。

## 5. 生成日期和 Markdown

1. 添加 **Current Date**（当前日期）。
2. 用 **Format Date**（格式化日期）分别设置自定义格式：
   - 日期：`yyyy-MM-dd`，保存为变量 `Date`。
   - 时间：`HHmmss`，保存为变量 `Time`。
3. 添加 **Text**（文本）动作，逐项插入对应魔法变量，生成：

```markdown
---
type: github
status: inbox
created: 2026-10-14
---

# Title

## Source

GitHub

## URL

https://github.com/owner/repository

## Captured Content

仅保存链接，待后续分析。

## Notes

待 AI 分析。
```

将示例中的 `type`、日期、标题、来源和 URL 替换为相应变量。不要把日期示例当作固定值。正文中的 Captured Content 与 Notes 在 V1 使用固定文本。

## 6. Base64 编码并上传

1. 对上一步的完整 Markdown 文本添加 **Base64 Encode**（Base64 编码），选择编码而不是解码；若提供换行选项，选择不插入换行。
2. 添加 **Get Contents of URL**（获取 URL 内容）。URL 填写：

   `https://api.github.com/repos/tony33-code/my-ai-memory/contents/inbox/DATE-TIME-SOURCE-SLUG.md`

3. 请求参数：
   - **Method**：`PUT`。
   - **Request Body**：选择 **JSON**。
   - JSON 的 `message`：`inbox: capture TITLE`。
   - JSON 的 `content`：Base64 Encode 动作的输出。
4. 请求头：
   - `Accept`：`application/vnd.github+json`。
   - `Authorization`：`Bearer YOUR_FINE_GRAINED_TOKEN`，将占位符替换为刚创建的 token。
   - `X-GitHub-Api-Version`：`2026-03-10`。
   - `Content-Type`：`application/json`（如果动作未自动设置）。
5. 在请求之后添加 **Show Result** 或 **Show Notification**，请求成功后显示“✓ 已保存到 AI Inbox”。请求动作报错时不要显示成功提示。

GitHub 会把新文件写到默认分支并为文件创建一次 commit；不需要手机执行 `git push`。若文件名相同，API 不会按本设置覆盖已有文件；出现冲突时更换文件名后重试。

## 7. 验收清单

创建快捷指令后逐项检查：

- [ ] 从 Safari 分享一个普通网页，AI Inbox 出现在共享表单中。
- [ ] 从 GitHub 分享一个仓库链接，AI Inbox 能成功保存。
- [ ] GitHub 仓库的 `inbox/` 中出现 Markdown 文件，Front Matter 的类型和日期正确。
- [ ] 文件正文保留原始 URL；文件名带日期、时间、来源和 slug。
- [ ] 成功时有明确提示；网络或 API 失败时不会显示成功。

测试文件确认无误后，可以在 GitHub 删除测试收藏，或保留为真实 Inbox 记录。未完成这些检查前，快捷指令状态仍是“待验收”。

## 常见错误

- **401**：token 无效、过期或请求头漏了 `Bearer `。
- **403**：token 没有该仓库的 Contents 写权限，或账户策略阻止访问。
- **404**：仓库路径或 token 的仓库授权范围不正确。
- **409 或 422**：可能是文件路径已存在或请求体内容无效；修改文件名或重新生成 Base64 后再试。

## 官方参考

- [Apple：从其他 App 的共享表单启动快捷指令](https://support.apple.com/guide/shortcuts/apd163eb9f95/ios)
- [Apple：快捷指令输入类型](https://support.apple.com/guide/shortcuts/apd7644168e1/ios)
- [GitHub：创建或更新仓库文件](https://docs.github.com/en/rest/repos/contents#create-or-update-file-contents)
- [GitHub：Fine-grained token 所需权限](https://docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens)
