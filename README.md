# My AI Memory

个人 AI 研究资料的轻量收集与整理仓库。V1 使用 Markdown 和 Git：手机分享链接进入 `inbox/`，Codex 在用户提出整理请求时分析并归档。

## 快速开始

1. 在 GitHub 创建一个空的私有仓库，然后把本目录推送上去；不要把访问令牌写进仓库。
2. 按 [iOS 快捷指令配置](docs/ios-shortcut-setup.md) 创建分享入口 **AI Inbox**。
3. 在 iPhone 的 X、GitHub 或 Safari 中分享链接，选择 **AI Inbox**。原始收藏以 Markdown 保存在 `inbox/`。
4. 在电脑上克隆仓库后，用 Codex 打开目录。可以说“分析 inbox 中所有未处理内容”或“查找我收藏的机器人项目”。

本地也可用 Python 3.10+（仅标准库）保存链接：

```powershell
py -3 scripts/capture.py https://github.com/pollen-robotics/microduck_rl
```

需要直接提交到 GitHub 时，在当前 PowerShell 会话设置环境变量，再运行 `--push`：

```powershell
$env:GITHUB_TOKEN = Read-Host 'GitHub fine-grained token'
$env:GITHUB_REPOSITORY = 'OWNER/my-ai-memory'
py -3 scripts/capture.py https://github.com/pollen-robotics/microduck_rl --push
```

令牌只需对目标私有仓库开放 **Contents: Read and write**。命令会先在本地 `inbox/` 保存文件，再用 GitHub Contents API 创建远端文件；上传失败时本地副本仍保留。

若本目录还没有 Git 远端，创建 GitHub 空仓库后在 PowerShell 运行：

```powershell
git remote add origin https://github.com/OWNER/my-ai-memory.git
git add .
git commit -m "Initialize My AI Memory V1"
git branch -M main
git push -u origin main
```

## 目录

```text
inbox/       新收藏及待整理内容
robotics/    机器人、VLA、控制与强化学习
llm/         LLM、Agent、RAG 与 MCP
papers/      论文和研究文章
tools/       工具、库和开发环境
reports/     按需生成的研究整理报告
templates/   Inbox 与知识卡片模板
scripts/     本地采集命令
docs/        快捷指令与整理工作流说明
```

## 数据约定

- 收藏文件用 YAML Front Matter 记录 `type`、`status` 和 `created`，正文保留标题、来源、URL、捕获内容和备注。
- 文件名使用本地时间戳，避免同一天重复收藏时覆盖文件：`YYYY-MM-DD-HHmmss-source-slug.md`。
- V1 不抓取 X/GitHub 页面、不自动摘要、不自动分类；分享的 URL 是原始记录，分析由 Codex 按需完成。
- 整理时按 [Codex 工作流](docs/inbox-workflow.md) 更新状态并生成分类知识卡片。Git 历史保留原始采集内容的版本。

## 安全

- 使用 GitHub 私有仓库。
- Fine-grained token 仅授权该仓库的 **Contents: Read and write**，设置有效期，不授予 Admin 或 Workflows 权限。
- 不把 token 放进 Markdown、快捷指令截图、Git 提交或 `.env` 文件。若 token 曾被提交，立即在 GitHub 撤销并重新创建。
