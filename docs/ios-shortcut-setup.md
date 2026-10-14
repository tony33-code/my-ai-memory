# iOS 快捷指令：AI Inbox

此快捷指令直接调用 GitHub Contents API，不需要自建服务器。它仅保存分享的 URL、标题、来源和时间；网页正文、X 推文内容和 AI 摘要留待后续版本。

## 一次性准备

1. 使用已创建的私有仓库 [`tony33-code/my-ai-memory`](https://github.com/tony33-code/my-ai-memory)。
2. 创建 Fine-grained personal access token：只选 `my-ai-memory`，授予 **Contents: Read and write**，设置有效期；不要授予 Admin 或 Workflows 权限。Token 是个人凭据，不要发给我或提交到仓库。
3. 在 iPhone 打开“快捷指令”，新建快捷指令并命名为 **AI Inbox**。
4. 打开快捷指令详情，启用“在共享表单中显示”，输入类型选择 **URLs** 和 **Safari Web Pages**。V1 保存网页链接；暂不接收纯文本、图片或页面正文。

## 配置动作

按顺序添加以下动作。API 地址使用仓库 `tony33-code/my-ai-memory`；请求头中的 `YOUR_FINE_GRAINED_TOKEN` 替换为刚创建的 token：

1. 使用 **快捷指令输入** 魔法变量。URL 输入直接使用；Safari Web Page 输入取它的 URL 属性。
2. 使用“获取 URL 的组件”从该 URL 取出主机和路径，并按主机设置来源与类型：
   - `github.com`：来源 `GitHub`，类型 `github`。
   - `x.com` 或 `twitter.com`：来源 `X`，类型 `x`。
   - 其他主机：来源为主机名，类型 `web`。
3. **获取当前日期**，格式化为 `yyyy-MM-dd`；另取当前时间，格式化为 `HHmmss`。
4. 用分享 URL 路径的末段生成标题；去掉 `.git`，将文件名中的空格和标点替换为连字符，形成文件名 slug。若路径为空，使用主机名。
5. **文本**动作生成下面的 Markdown。`Title`、`Source`、`URL` 等位置用上一步变量替换：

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

   将示例日期、类型、来源和 URL 替换为变量或对应值。
6. 对上述 Markdown 文本执行 **Base64 编码**，换行选“无”（如果系统显示该选项）。
7. 添加 **获取 URL 内容**：
   - URL：`https://api.github.com/repos/tony33-code/my-ai-memory/contents/inbox/DATE-TIME-SOURCE-SLUG.md`
   - 方法：`PUT`
   - 请求体：JSON
   - JSON 字段 `message`：`inbox: capture TITLE`
   - JSON 字段 `content`：上一步 Base64 编码结果
   - 请求头 `Accept`：`application/vnd.github+json`
   - 请求头 `Authorization`：`Bearer YOUR_FINE_GRAINED_TOKEN`
   - 请求头 `X-GitHub-Api-Version`：`2026-03-10`
8. 请求成功后显示“✓ 已保存到 AI Inbox”。若请求失败，检查快捷指令显示的错误，并核对网络、仓库名和 token 权限。

文件名格式为 `YYYY-MM-DD-HHmmss-source-slug.md`，避免同一天收藏多条时覆盖。`source` 使用 `github`、`x` 或 `web`，标题 slug 只保留小写字母、数字和连字符。创建文件使用 GitHub REST API 的 `PUT /repos/{owner}/{repo}/contents/{path}`，正文的 `content` 字段必须是 Base64。不要为本快捷指令授予删除、管理仓库或修改 Actions 工作流的权限。

## 验收

先从 Safari 分享一条普通网页 URL，再从 GitHub 分享一个仓库 URL。确认快捷指令显示成功，并且 GitHub 私有仓库的 `inbox/` 下各出现一份 Markdown 文件，类型、日期、来源和 URL 正确。若失败，检查仓库名、token 所选仓库、Contents 写权限、API 请求方法和 Base64 内容。

## API 参考

- [GitHub REST API：Repository contents](https://docs.github.com/en/rest/repos/contents)
- [GitHub fine-grained token 所需权限](https://docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens)
- [Apple Shortcuts：共享表单输入](https://support.apple.com/guide/shortcuts/receive-onscreen-items-from-other-apps-apd350ce757a/ios)
- [Apple Shortcuts：iPhone/iPad 输入类型](https://support.apple.com/guide/shortcuts/understand-input-types-apd7644168e1/ios)
