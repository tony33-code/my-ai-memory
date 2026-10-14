# Codex Agent Workflow：AI 知识整理工作流

## 目标

让 Codex 在用户提出任务后帮助阅读、核实和整理个人收藏。Codex 不在后台自动读取 Inbox，也不自动执行定时整理。

## 当前 V1 工作目录

仓库：[`tony33-code/my-ai-memory`](https://github.com/tony33-code/my-ai-memory)，本地目录名为 `my-ai-memory`。电脑可克隆仓库后在 Codex 中打开：

```powershell
git clone https://github.com/tony33-code/my-ai-memory.git
cd my-ai-memory
```

当前目录：

```text
inbox/       原始链接记录
robotics/    机器人、VLA、控制与强化学习
llm/         LLM、Agent、RAG 与 MCP
papers/      论文和研究文章
tools/       软件和开发工具
reports/     按请求生成的报告
templates/   Inbox、知识卡片和日报模板
scripts/     本地采集工具
docs/        操作说明
```

## V1 边界

- Inbox 记录是 URL、标题、来源、日期，以及可选的备注或分享文本。
- iOS 快捷指令配置见 [iOS 快捷指令设置](docs/ios-shortcut-setup.md)。在用户于设备上完成安装和验收前，不得声称手机采集链路已验证。
- Codex 只在用户提出请求后分析；不自动抓取 X/GitHub 页面，不自动生成摘要或分类。
- 用户请求外部信息核实或研究分析时，才访问链接和一手来源；不可访问时清楚标注限制。

## Inbox 处理

推荐请求：

```text
分析 inbox 中所有未处理内容，核实重要信息，生成分类知识卡片，并列出处理结果。
```

处理步骤：

1. 列出所有 `status: inbox` 文件，并逐个阅读，避免只凭文件名判断。
2. 将正在处理的记录改为 `analyzing`。
3. 根据原始 URL 和可核实资料判断分类，说明来源事实、推断和待核实内容。
4. 对有价值的内容使用 `templates/project.md` 或 `templates/x-post.md` 创建知识卡片。
5. 完成后把原记录状态更新为 `processed`，并移动到相应分类目录；低价值内容保留在 Inbox 并标记为 `archived`。
6. 汇总新增卡片、归档项和仍需用户判断的问题。不要删除原始信息或自动推送仓库。

状态含义：

- `inbox`：等待处理。
- `analyzing`：正在处理。
- `processed`：已形成分类记录。
- `archived`：保留但暂不深入研究。

## GitHub 项目和 X 内容

用户请求分析 GitHub 项目时，可按任务范围查看项目说明、目录结构、依赖、许可证、发布记录和一手资料。只有实际核实过的内容才写成事实。

用户请求分析 X 内容时，先确认推文正文是否可访问。若只有 URL，记录只能证明收藏了该链接，不能代替推文内容；无法访问时，不要编造作者观点或技术细节。

## 查询与报告

查询时同时检查 Inbox 和分类目录，并在回答中指出相关文件和来源 URL。日报、跨项目比较以及长篇研究报告只在用户明确要求时写入 `reports/`。

完整执行规范见仓库 `AGENTS.md` 和 [docs/inbox-workflow.md](docs/inbox-workflow.md)。

## 模板示例

项目卡片至少包括项目定位、来源链接、技术栈、结构、与当前研究的关系、评估依据和下一步。不要把示例技术栈或价值评分直接当作项目事实。
