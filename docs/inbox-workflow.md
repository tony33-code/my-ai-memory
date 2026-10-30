# My AI Memory：项目说明与 Inbox 工作流

## 项目目标与数据流

用轻量、可迁移的方式保存日常发现的 X、GitHub、论文和技术文章链接，并在用户提出请求时让 Codex 帮助核实、整理和检索。Markdown 是主要数据格式，Git 保存变更历史。

手机或电脑分享链接 → GitHub 私有仓库保存 Markdown → 用户提出任务 → Codex 按需分析并整理知识卡片。

使用 Inbox 时，按本文件中的流程处理用户指定的条目或范围。

## 采集与整理

- 仓库为私有仓库：[tony33-code/my-ai-memory](https://github.com/tony33-code/my-ai-memory)，默认分支为 main。
- 本地采集脚本 scripts/capture.py 可以将记录保存到本地 inbox/，也可以通过 GitHub Contents API 创建远端文件；上传失败时会保留本地副本。
- iPhone 快捷指令设置说明见 [iOS 快捷指令设置](ios-shortcut-setup.md)。
- 采集记录包含 URL、标题、来源、创建日期和可选备注或分享文本；用户提出整理请求后，再核实来源并生成可追溯的知识卡片。

## 仓库目录

- inbox/：新收藏及待整理的 Markdown 文件，直接保存在此目录，不按日期建立子目录。
- robotics/：机器人、VLA、控制和强化学习。
- llm/：LLM、Agent、RAG 和 MCP。
- papers/：论文和研究文章。
- tools/：通用软件和开发工具。
- reports/：按用户请求生成的研究报告。
- templates/：Inbox、知识卡片和日报模板。
- scripts/：Python 本地采集脚本。
- docs/：项目工作流和 iPhone 快捷指令说明。

## Inbox 数据格式与命名

Front Matter 使用 type、status 和 created 字段；类型为 github、x 或 web，状态为 inbox、analyzing、processed 或 archived。正文包括标题、来源、原始 URL、Captured Content 和 Notes。采集格式以 [templates/inbox.md](../templates/inbox.md) 为起点。

例如：

~~~yaml
---
type: github
status: inbox
created: 2026-10-14
---
~~~

Markdown 文件直接保存在 inbox/ 根层，不按年、月或日期创建子目录。文件名使用不含斜杠的本地时间戳，例如 2026-10-14-153012-web.md。同一秒发生重名时，本地 CLI 会为文件名添加序号。

## 在 Codex 中使用仓库

可以克隆私有仓库后在 Codex 中打开本地目录：

~~~powershell
git clone https://github.com/tony33-code/my-ai-memory.git
cd my-ai-memory
~~~

请求示例：

- 分析 Inbox 中所有未处理内容，核实重要信息，生成分类知识卡片，并列出处理结果。
- 查找收藏的机器人强化学习项目，并比较依赖和运行方式。
- 汇总收藏的 VLA 模型，标明哪些信息已经核实。

## Inbox 整理规则

处理前先清点并逐条阅读所有 status 为 inbox 的 Markdown 文件，不要只凭文件名分类，也不要跳过记录。保留原始 URL 和用户备注。

用户要求分析或核实时，访问收藏链接及相关一手资料；将来源原文、已核实事实、分析判断和待核实内容区分清楚。页面不可访问时说明限制，不要猜测或编造原文内容。

## 整理流程

只有用户提出整理请求时才处理 Inbox；用户指定单条或范围时，只处理指定内容。

1. **清点范围**：若用户要求处理 Inbox 全部内容，先列出并逐条阅读所有 `status: inbox` 文件，记录总数；不能只看文件名或跳过难以访问的条目。
2. **开始处理**：实际开始分析某条记录时，才将其状态改为 `analyzing`。保留原始 URL、分享文本和用户备注。
3. **查看来源**：打开收藏链接，按内容查阅官方仓库、论文正文、出版页面或其他一手来源。记录页面是否可访问和核查日期。二手来源只能作为补充，不能冒充一手证据。
4. **拆分结论**：卡片中分别写明收藏内容/来源自述、已核实事实、Codex 的分析判断、待核实项。核实事实附可直接定位的来源链接；推断使用明确措辞，不写成事实。
5. **生成卡片**：按主要贡献选择 `robotics/`、`llm/`、`papers/` 或 `tools/`，使用对应模板。文件名采用简洁的小写 kebab-case；卡片保留来源 URL 和 Inbox 记录路径。
6. **完成或恢复**：卡片内容完整后才把 Inbox 记录移到分类目录并设为 `processed`。如果页面无法访问且记录没有足够正文，恢复状态为 `inbox`，不生成臆测内容，并汇报阻塞原因。低价值条目只有在用户要求或认可后才设为 `archived`。
7. **批次总结**：报告读取数量、形成的卡片、仍留在 Inbox 的条目及其原因，并指出需要用户判断的事项。不要自动创建日报或跨主题报告。

### 知识卡片的最低内容要求

- **来源和追溯**：原始 URL、Inbox 记录路径、来源可访问状态；必要时注明核查日期。
- **原始内容**：只复述 Inbox 实际保存的内容或来源页面明确写出的内容。不能访问页面时，明确标注，不得补写。
- **已核实事实**：逐项附官方或一手来源链接；缺少证据的内容放入待核实项。
- **分析判断**：说明判断依据和适用范围；不要把推测写成来源结论。
- **后续动作**：只列与收藏价值有关的阅读、复现或比较事项；不自动开始运行项目或部署服务。

推荐请求：“分析 Inbox 中所有未处理内容，逐条核实并生成知识卡片；保留无法访问的记录，最后汇总完成项和阻塞项。”

状态含义：

- `inbox`：等待处理。
- `analyzing`：正在处理。
- `processed`：已形成分类记录。
- `archived`：保留但暂不深入研究。

知识卡片按内容使用 [templates/project.md](../templates/project.md)、[templates/x-post.md](../templates/x-post.md) 或 [templates/research-note.md](../templates/research-note.md)。未核实字段明确标为“待核实”。

### 分类建议

- 机器人、VLA、ROS、Isaac、机器人强化学习和控制：robotics/
- LLM、Agent、Transformer、RAG 和 MCP：llm/
- 论文、预印本和研究文章：papers/
- 通用软件、库和开发工具：tools/
- 跨类别内容放到最贴近其主要贡献的目录，并在卡片中注明相关类别。

### GitHub 项目和 X 内容

分析 GitHub 项目时，可按任务范围查看项目说明、目录结构、依赖、许可证、发布记录和一手资料。只有实际核实过的信息才写成事实。

分析 X 内容时，先确认推文正文是否可访问。只有 URL 时，记录只能证明收藏了该链接，不能代替推文内容；无法访问时，不要编造作者观点或技术细节。

### 查询与报告

查询时同时检查 Inbox 和分类目录，避免遗漏尚未整理的收藏。在结论中指出对应文件和来源 URL，并标明不确定性。

只有用户明确要求时，才在 reports/ 创建日报、跨项目比较或长篇研究报告。日报使用 [templates/daily-summary.md](../templates/daily-summary.md)，整理发现、推荐深挖项、关联知识和下一步行动。

## 相关文档

- [iPhone AI Inbox 快捷指令设置与实现](ios-shortcut-setup.md)
- [Codex 执行约定](../AGENTS.md)
- [README 快速开始](../README.md)
