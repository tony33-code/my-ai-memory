# My AI Memory

个人 AI 研究资料的 Markdown 收集、归档和检索仓库。V1 用 GitHub 私有仓库保存原始链接，用 Codex 在用户提出请求后整理和分析。

## 当前状态

- 仓库：[tony33-code/my-ai-memory](https://github.com/tony33-code/my-ai-memory)，私有仓库，默认分支 `main`。
- 已有本地 Python 采集脚本 `scripts/capture.py`，可保存到本地 `inbox/`，也可用 Fine-grained token 直接提交到 GitHub。
- iPhone 快捷指令需要在手机上按 [逐步搭建说明](docs/ios-shortcut-setup.md) 从空白创建并验收；当前没有可直接导入的 Apple 签名文件或 iCloud 分享链接。
- V1 只保存 URL、标题、来源和时间，不抓取网页正文或自动摘要；本地脚本可推断标题，iPhone 快捷指令首版先用固定标题 `Saved Link`、来源 `Web` 和类型 `web`。
- V2 已加入按需分析工作流和项目、X、论文/网页知识卡片模板；Codex 仅在你提出请求后分析，不会后台扫描或自动处理 Inbox。

## 快速开始

克隆私有仓库并在 Codex 中打开：

```powershell
git clone https://github.com/tony33-code/my-ai-memory.git
cd my-ai-memory
```

### 本地保存链接

需要 Python 3.10+，脚本只用标准库：

```powershell
py -3 scripts/capture.py https://github.com/pollen-robotics/microduck_rl
```

文件会写入本地 `inbox/`。可通过 `--title`、`--note` 和 `--content` 提供标题、备注或随链接分享的文本。

### 直接保存到 GitHub

先创建只授权本仓库 **Contents: Read and write** 的 Fine-grained token，再在当前 PowerShell 会话中设置 `GITHUB_TOKEN` 和仓库名：

```powershell
$secureToken = Read-Host 'GitHub fine-grained token' -AsSecureString
$tokenPointer = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secureToken)
try {
    $env:GITHUB_TOKEN = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($tokenPointer)
    $env:GITHUB_REPOSITORY = 'tony33-code/my-ai-memory'
    py -3 scripts/capture.py https://github.com/pollen-robotics/microduck_rl --push
}
finally {
    [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($tokenPointer)
    Remove-Item Env:GITHUB_TOKEN -ErrorAction SilentlyContinue
    Remove-Variable secureToken, tokenPointer -ErrorAction SilentlyContinue
}
```

脚本先在本地写入 Markdown，再调用 GitHub Contents API 创建远端文件；上传失败时保留本地文件。不要把 token 写入文件、提交、快捷指令截图或共享的快捷指令。

### iPhone 分享入口

按 [iPhone 快捷指令逐步搭建说明](docs/ios-shortcut-setup.md) 设置 **AI Inbox**。快捷指令接收 URL 或 Safari 网页，并通过 GitHub API 在仓库中创建 Markdown 文件。你需要在 GitHub 创建 token，并在自己的 iPhone 上添加快捷指令；token 不要发给他人。

### Codex 整理

在 Codex 中打开克隆后的目录，可以提出：

- “分析 inbox 中所有未处理内容，按模板分类整理。”
- “查找我收藏的机器人强化学习项目。”
- “比较收藏的 VLA 项目，并标明哪些信息已核实。”

按需分析规则和请求示例见 [Codex Inbox 工作流](docs/inbox-workflow.md)。

## 目录

```text
inbox/       新收藏及待整理 Markdown（文件直接保存在此目录，不按日期建子目录）
robotics/    机器人、VLA、控制与强化学习
llm/         LLM、Agent、RAG 与 MCP
papers/      论文和研究文章
tools/       工具、库和开发环境
reports/     按需生成的研究整理报告
templates/   Inbox、项目、X、论文/网页知识卡片和日报模板
scripts/     本地采集命令
docs/        快捷指令设置与 Codex 整理工作流
```

## 数据约定

- Front Matter 使用 `type`、`status` 和 `created`；状态包括 `inbox`、`analyzing`、`processed`、`archived`。
- 文件直接保存在 `inbox/` 根层，不按日期建子目录。文件名使用本地时间：`YYYY-MM-DD-HHmmss-source-slug.md`。同一秒发生同名冲突时，CLI 会为本地文件添加序号。
- iOS 快捷指令默认只保存链接。正文和 AI 分析由 Codex 在用户提出请求后按需处理。
- 整理时遵循 [项目说明与 Inbox 工作流](docs/inbox-workflow.md) 和仓库内的 `AGENTS.md`。Git 历史保留改动记录。

## 安全

- 仓库为私有仓库。
- Fine-grained token 只授权该仓库的 **Contents: Read and write**，设置有效期；不要授予 Admin 或 Workflows 权限。
- 不要把 token 提交到仓库或分享含 token 的快捷指令。若 token 暴露，立即在 GitHub 撤销并重新创建。
