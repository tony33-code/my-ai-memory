# iPhone 快捷指令：一步步搭建 AI Inbox

按下面顺序在 iPhone 上搭建一个简单版本：从分享表单接收链接，并把 Markdown 记录直接写入 `tony33-code/my-ai-memory` 的 `inbox/` 根层。所有记录都是 `inbox/*.md`，不按日期建立子目录。第一版固定使用标题 `Saved Link`、来源 `Web` 和类型 `web`；不抓取网页正文，也不自动摘要或分类。

## 实现概览、支持范围与当前状态

- 使用流程：从 iPhone 分享表单接收 URL，经 GitHub Contents API 的 PUT 请求创建 Markdown 文件；GitHub 会为文件写入生成 commit。
- 可分享 Safari、GitHub、X 等来源提供的链接。当前简版统一记录为来源 Web、类型 web、标题 Saved Link，不自动判断来源类型或提取网页标题。
- 记录包含 Front Matter、标题、来源、原始 URL、捕获说明和待分析备注。文件直接写入 inbox/ 根层，文件名使用连字符分隔的日期时间，不创建日期子目录。
- 不抓取网页正文或 X 推文，不自动摘要或分类，也不保存图片和截图。
- 快捷指令尚需用户在 iPhone 上创建并验收；这份设置文档不代表设备端已经安装或通过端到端验证。
- Fine-grained token 仅授权 my-ai-memory 仓库的 Contents: Read and write。不要授予 Admin 或 Actions / Workflows 权限，也不要分享、截图或提交 token。

## 已经搭建过快捷指令时：只修正日期和路径

保留 `inbox/` 目录。之前生成 `inbox/2026/10/14` 是因为日期变量带有 `/`；GitHub 把 API 地址中的每个 `/` 当成路径分隔符，因而显示出年、月子目录。

在现有快捷指令中按下面方式改：

1. 保留 **Current Date**（当前日期）动作和 **SharedURL** 变量。删除 `Now`、`CaptureDate`、`FileStamp` 这三个 **Set Variable**（设定变量）动作。
2. 打开第一个 **Format Date**（格式化日期），输入改选 **Current Date** 动作的结果；格式设为 `yyyy-MM-dd`，时间格式选「无」。
3. 打开第二个 **Format Date**，输入也改选 **Current Date** 动作的结果；格式设为 `yyyy-MM-dd-HHmmss`，时间格式选「无」。
4. 在 Markdown **Text** 动作的 `created:` 后，插入第一个 **Format Date** 的蓝色圆角输出标签；在 `## URL` 下插入 `SharedURL` 标签。
5. 在 API 地址 **Text** 动作中，保留固定前缀 `https://api.github.com/repos/tony33-code/my-ai-memory/contents/inbox/`，在末尾 `/` 后插入第二个 **Format Date** 的蓝色圆角输出标签，再紧接着输入 `-web.md`。
6. 在 API 请求前临时添加 **Show Result**（显示结果）检查地址。必须看到类似 `/inbox/2026-10-14-180100-web.md` 的单层路径；确认没有 `/2026/10/14/` 后，再执行上传。

这只修正 iPhone 快捷指令和本文档。`scripts/capture.py` 已经把 `.md` 文件平铺保存在本地 `inbox/` 根层，不需要改 Python 代码。

## 关于直接导入

我无法从当前 Windows 工作区提供可直接添加的签名 `.shortcut` 文件或 iCloud 链接。脚本生成的原始 `.shortcut` 文件不能保证 iPhone 接受；Apple 的官方分享流程需要从「快捷指令」App 分享 iCloud 链接或经过验证的文件。当前环境没有你的 Apple 设备或 Apple 账户会话，无法替你完成验证和发布。下面是手机上从空白开始的完整操作步骤。

## 第一步：创建 GitHub Token

先把 token 准备好，设置快捷指令时就不用来回切换。

1. 在 iPhone Safari 打开 [GitHub Fine-grained token 设置](https://github.com/settings/personal-access-tokens/new)，登录 GitHub。
2. **Token name** 填 `AI Inbox iPhone`，**Expiration** 选你能接受的有效期。
3. **Resource owner** 选 `tony33-code`。
4. **Repository access** 选 `Only select repositories`，然后只勾选 `my-ai-memory`。
5. 展开 **Repository permissions**，将 **Contents** 设为 **Read and write**。其他权限保持默认。
6. 点 **Generate token**，复制生成的 token 暂存好。GitHub 只在创建时显示完整值。

token 是秘密：不要发给我、写进仓库文件或截图，也不要分享含有 token 的快捷指令。若泄露，在 GitHub 撤销并重新创建。

## 第二步：创建快捷指令并打开分享表单

1. 打开 iPhone「快捷指令」App，进入「所有快捷指令」。
2. 点右上角 **＋**，点顶部名称，将名称改为 **AI Inbox**。
3. 点名称旁边的 **ⓘ / 详情**，打开 **在共享表单中显示**。
4. 输入类型只勾选 **URL** 和 **Safari 网页**，然后点「完成」回到编辑器。
5. 如果系统在动作列表顶部自动出现“接收共享表单中的内容”，保留默认设置。

添加动作时，在编辑器底部点 **搜索动作**，输入下面写出的英文或中文动作名，再点搜索结果。系统语言不同，动作名称可能略有差异。

## 第三步：按顺序添加并设置动作

### 动作 1：从分享内容中取 URL

搜索 **Get URLs from Input**（从输入中获取 URL），添加后确认输入是 **快捷指令输入**。通常系统会自动连接，不用改。

如果找不到这个动作，对 Safari 分享可以搜索 **Get Details of Safari Web Page**（获取 Safari 网页的详细信息），然后把详情选为 **URL**。其他 App 分享时仍优先使用“从输入中获取 URL”。如果分享来源只传普通文字而不是 URL，本版不会把文字转换成链接。

### 动作 2：取列表第一项

搜索 **Get Item from List**（从列表中获取项目），添加后点选择方式，改为 **第一项**。输入保持连接动作 1 的结果。

### 动作 3：保存分享链接变量

搜索 **Set Variable**（设定变量），添加后：

1. 点变量名称字段，输入 `SharedURL`。
2. 点右侧输入字段，选择动作 2 的「项目」结果。

### 动作 4：获取当前日期

搜索 **Current Date**（当前日期）并添加，保持默认设置。

### 动作 5：格式化记录日期

搜索 **Format Date**（格式化日期），添加后设置：

1. 输入选择动作 4 的「当前日期」结果。
2. 点 **日期格式**，选择 **自定**，格式填写 `yyyy-MM-dd`。
3. **时间格式** 选择 **无**。

### 动作 6：格式化文件名时间戳

再添加 **Format Date**（格式化日期）：输入也选择动作 4 的「当前日期」结果；日期格式选择 **自定**，填写 `yyyy-MM-dd-HHmmss`；时间格式选择 **无**。

日期格式使用大写 `MM` 表示月份、小写 `mm` 表示分钟；自定义格式遵循 Unicode 日期格式规则。不要再添加 `Set Variable` 保存这两个格式化结果，后续直接使用格式化动作的输出，避免日期变量按手机地区显示成带 `/` 的文本。

调试时可临时在动作 6 后添加 **Show**（显示），输入选动作 6 刚生成的「格式化后的日期」。从 Safari 网页的分享菜单运行 **AI Inbox** 来测试；直接在编辑器里点播放键时没有分享输入，前面的取 URL 动作可能先停止。

### 动作 7：生成 Markdown 内容

搜索 **Text**（文本），添加后输入下面的固定内容：

```markdown
---
type: web
status: inbox
created:
---

# Saved Link

## Source

Web

## URL


## Captured Content

仅保存链接，待后续分析。

## Notes

待 AI 分析。
```

然后插入两个变量：

1. 把光标放在 `created:` 后面，先输入一个空格，再点键盘上方的 **选择变量**（有些版本显示为魔法变量图标），选择动作 5「格式化日期」的结果。
2. 把光标放在 `## URL` 下方的空行，点 **选择变量**，选择 `SharedURL`。

日期和 URL 都要显示为圆角变量标签；不要把变量名称当普通文字打进去。

### 动作 8：将 Markdown 编码为 Base64

搜索 **Base64 Encode**（Base64 编码），添加后把输入连接到动作 7 的「文本」结果，模式选择 **编码**。如果出现换行选项，选择 **无**。

### 动作 9：拼出 GitHub API 地址

搜索并添加另一个 **Text**（文本）。这里要拼成“固定前缀 + 动作 6 的格式化日期结果 + 固定后缀”，中间不要加空格或换行。日期结果必须作为一个圆角变量标签插入；不要用原始「当前日期」变量，也不要手动输入变量名称：

1. 先输入固定前缀：

   ```text
   https://api.github.com/repos/tony33-code/my-ai-memory/contents/inbox/
   ```

2. 把光标留在最后的 `/` 后面，点 **选择变量**，选择动作 6「格式化日期」的结果。系统可能把它显示为「格式化日期」或「Formatted Date」；如果列表里有两个同名结果，选动作 6 的那个。
3. 紧接着在变量标签后输入固定后缀：

   ```text
   -web.md
   ```

拼好后，文本动作里依次是前缀、一个代表动作 6 输出的圆角变量标签、后缀。不要把变量名称当普通文字输入。运行时地址必须只有 `inbox/` 这一层目录，类似下面这样；日期时间只是示例，不要照抄：

```text
https://api.github.com/repos/tony33-code/my-ai-memory/contents/inbox/2026-10-14-153012-web.md
```

检查时可在这个文本动作后临时添加 **Show Result**（显示结果），运行一次并确认结果中 `/inbox/` 后面是带连字符的日期时间，并以 `-web.md` 结尾。正确示例是 `/inbox/2026-10-14-153012-web.md`。如果出现 `/inbox/2026/10/14`，说明插入的是原始日期或地区格式日期；GitHub 会把路径中的 `/` 当成目录分隔符。确认地址正确后再上传，并移除临时检查动作。

### 动作 10：配置 GitHub 上传请求

搜索 **Get Contents of URL**（获取 URL 内容），添加后按顺序设置：

1. 点 URL 输入框，清除原内容，点 **选择变量**，选择动作 9 的「文本」结果。
2. 展开 **显示更多**（或点动作里的展开箭头），将 **方法** 从 `GET` 改为 **PUT**。
3. 点 **请求正文**，选择 **JSON**。
4. 在 JSON 项目里点 **添加新字段** 两次，创建两行；每行的类型都选「文本」：
   - 第一行：键填 `message`，值填 `inbox: capture`。
   - 第二行：键填 `content`，点值输入框上方的 **选择变量**，选择动作 8 Base64 编码的结果。
5. 滚动到 **请求头**，点 **添加新请求头**（有些版本显示为「添加新字段」），添加以下三项：
   - 名称 `Accept`；值 `application/vnd.github+json`。
   - 名称 `Authorization`；值先输入 `Bearer `，保留末尾一个空格，再粘贴刚才创建的完整 token。不要输入尖括号或示例省略号。
   - 名称 `X-GitHub-Api-Version`；值 `2026-03-10`。

选择 JSON 正文后通常会自动设置内容类型，不必另加 `Content-Type` 请求头。

### 动作 11：显示 API 响应

搜索 **Show Result**（显示结果），添加后把输入设为动作 10「获取 URL 内容」的结果。请求成功时可以看到 GitHub 返回的 `content`、`path` 或 `commit` 信息；请求失败时先按下面的错误说明排查。

## 第四步：运行并检查

1. 在 Safari 打开任意网页，点 **分享**，向下找到 **AI Inbox** 并点它。
2. 如果 iPhone 询问是否允许连接 GitHub 或访问网络，选择允许。
3. 检查显示的 API 响应；然后打开私有仓库 `tony33-code/my-ai-memory`，进入 `inbox/`。
4. 新 Markdown 应直接显示在 `inbox/` 中，不会有 `2026/10/14/` 这样的子目录。确认 `created` 日期、原始 URL 和 Front Matter 正确。文件名应类似 `2026-10-14-153012-web.md`。

5. 再从 GitHub 分享仓库链接，确认链接也能保存且保留原始 URL。当前简版的来源字段仍会显示 Web，这是预期行为。

## 后续增强

只有 V1 稳定后，再考虑自动读取网页标题、获取网页或推文正文、添加快速备注、保存图片或生成 AI 摘要。这些能力不属于当前实现。

## 常见错误

- **共享菜单里找不到 AI Inbox**：打开快捷指令详情，确认开启「在共享表单中显示」，并勾选 URL 或 Safari 网页输入类型。
- **临时「显示」动作没有出现**：从 Safari 打开一个网页，点「分享」并选择 AI Inbox；本快捷指令需要分享输入，直接在编辑器播放可能在取 URL 时提前停止。
- **Markdown 里的 URL 为空**：确认动作 1 使用分享输入、动作 2 选择第一项、动作 3 的 `SharedURL` 使用动作 2 的结果；还要在动作 7 的 `## URL` 下方插入 `SharedURL` 圆角变量标签，不要只留空行或把变量名当普通文字输入。
- **文件被放进 `inbox/2026/10/14/` 等子目录**：检查动作 9 的地址文本是否插入动作 6「格式化日期」输出；不能插入动作 4「当前日期」或任何默认地区格式日期。日期时间应显示为 `2026-10-14-153012` 这种没有 `/` 的文本。
- **401**：检查 token 是否完整、是否过期，以及 `Authorization` 是否为 `Bearer ` 加一个空格再加 token。
- **403**：确认 token 仅授权仓库 `my-ai-memory` 时，Contents 权限设为了 **Read and write**。
- **404**：检查仓库地址是否拼成 `tony33-code/my-ai-memory`，并确认 token 授权了这个私有仓库。
- **422，提示 `"sha" wasn't supplied.`**：GitHub 收到的目标文件路径已经存在；本快捷指令按“新建文件”配置，没有提供更新旧文件所需的 `sha`。如果文件路径显示为 `inbox/-web.md`，说明日期时间为空；如果路径出现 `inbox/2026/10/14`，说明日期时间里带了 `/`。分别按动作 9 的检查方法修复变量和值后重试，不必删除已有记录。
- **409 或其他 422**：检查动作 10 的 JSON 是否包含 `message` 和 `content` 两项，并确认 `content` 使用动作 8 的 Base64 编码结果。

## 官方参考

- [Apple：从其他 App 的共享表单启动快捷指令](https://support.apple.com/guide/shortcuts/apd163eb9f95/ios)
- [Apple：快捷指令输入类型](https://support.apple.com/guide/shortcuts/apd7644168e1/ios)
- [Apple：快捷指令变量类型与魔法变量](https://support.apple.com/guide/shortcuts/apdd2b316022/ios)
- [Apple：快捷指令中的自定义日期格式](https://support.apple.com/guide/shortcuts/apd8d9b19184/ios)
- [Apple：分享快捷指令（iCloud 链接或文件）](https://support.apple.com/guide/shortcuts/apdf01f8c054/ios)
- [GitHub：创建或更新仓库文件](https://docs.github.com/en/rest/repos/contents#create-or-update-file-contents)
- [GitHub：Fine-grained token 所需权限](https://docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens)
