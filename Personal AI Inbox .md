# Personal AI Inbox：个人 AI 知识收集与分析系统

## 项目目标

用轻量、可迁移的方式保存日常发现的 X、GitHub、论文和技术文章链接，并在需要时让 AI 帮助核实、整理和检索。

期望流程：

```text
手机或电脑采集链接
        ↓
GitHub 私有仓库保存 Markdown
        ↓
用户提出任务
        ↓
Codex 按需分析并整理知识卡片
```

## 当前 V1 状态

仓库已建立：[tony33-code/my-ai-memory](https://github.com/tony33-code/my-ai-memory)，为私有仓库，默认分支为 `main`。

已具备：

- Markdown 仓库结构、Front Matter 约定、分类目录和整理模板。
- `scripts/capture.py`：本地保存 URL，可选通过 GitHub Contents API 创建远端文件。
- Codex 整理规则和 Inbox 工作流文档。

待在用户设备上完成：

- 在 GitHub 创建仅有本仓库 Contents 写权限的 Fine-grained token。
- 按 [iOS 快捷指令设置说明](docs/ios-shortcut-setup.md) 创建 **AI Inbox** 并完成 iPhone 验收。当前仓库只有操作文档，没有已安装或已验证的快捷指令。

V1 不包含自动读取网页正文、X 推文抓取、自动摘要、自动分类、定时任务、Embedding 或向量数据库。不要把后续构想描述成当前能力。

## 主要设计原则

### 手机负责快速采集

目标体验是“分享链接 → 选择 AI Inbox → 收到保存结果”。V1 不要求手机端分类或写长备注。快捷指令只应接收 URL 和 Safari 网页类型，不保存网页正文。

### Markdown 是数据格式

Markdown 和 YAML Front Matter 易读、便于 Git 版本管理，也不绑定单一笔记平台。每条收藏保留来源 URL，分析结论应注明可核实依据。

### GitHub 是远端存储

使用私有仓库同步资料。电脑可克隆仓库后在 Codex 中打开；iPhone 快捷指令通过 Contents API 创建文件。CLI 的本地保存与 API 上传分别处理，上传失败时本地副本仍保留。

## 仓库结构

```text
inbox/       新收藏与待整理记录
robotics/    机器人、VLA、控制和强化学习
llm/         LLM、Agent、RAG 和 MCP
papers/      论文与研究文章
tools/       通用软件和开发工具
reports/     按请求生成的研究报告
templates/   Inbox、知识卡片和日报模板
scripts/     Python 本地采集脚本
docs/        iOS 快捷指令和 Codex 工作流说明
```

## Inbox 数据格式

Front Matter 中使用日期字段 `created`，而不是 `date`：

```markdown
---
type: github
status: inbox
created: 2026-10-14
---

# microduck_rl

## Source

GitHub

## URL

https://github.com/pollen-robotics/microduck_rl

## Captured Content

仅保存链接，待后续分析。

## Notes

待 AI 分析。
```

类型为 `github`、`x` 或 `web`。状态为 `inbox`、`analyzing`、`processed` 或 `archived`。文件名使用本地时间戳，以免普通情况下同一天收藏的链接互相覆盖。

## Codex 整理流程

1. 用户提出整理或查询请求后，清点 Inbox 中的待处理记录。
2. 逐条阅读原文记录；需要时查阅链接和其他一手来源。
3. 建立分类知识卡片，并区分来源事实、分析结论和未核实信息。
4. 完成后更新状态和文件位置；保留原始 URL、备注及 Git 历史。
5. 仅在用户要求时生成日报、跨项目比较或其他报告。

具体规则见 [Codex Agent 工作流](<Codex Agent Workflow .md>)、[Inbox 整理流程](docs/inbox-workflow.md) 和 `AGENTS.md`。

## 后续路线

- **V2：** 在用户确认范围后，探索更自动化的摘要或分类。
- **V3：** 按需增加 GitHub 项目和论文的结构化分析。
- **V4：** 评估全文搜索、Embedding 和 MCP 的实际需求。
- **V5：** 根据使用经验发展为个人研究助手。

升级以真实使用痛点为依据；V1 先保证链接可靠保存、来源可追溯和人工可复核。
