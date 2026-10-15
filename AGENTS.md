# My AI Memory 工作约定

本仓库用 Markdown 和 Git 保存个人研究资料。V1 通过 Python 脚本和由用户在 iPhone 上创建的 **AI Inbox** 快捷指令采集链接；V2 由 Codex 在用户提出请求后按统一流程核实、分析并整理内容。

## 当前功能边界

- V1 保存 URL、标题、来源、创建日期和可选备注/分享文本。
- V2 分析仅由用户请求触发；采集时不自动抓取网页、X 推文或 GitHub README，也不后台摘要、分类或生成报告。
- 处理时将收藏原文、已核实事实、分析判断和待核实内容分开记录，并保留可追溯来源。
- iOS 快捷指令目前只有配置文档；未在设备上安装或验收时，不得描述为已完成。
- 用户未明确要求时，不提交、推送或通过外部 API 写入资料。

## 处理 Inbox

- 新采集记录以 `.md` 文件直接放在 `inbox/` 根层；文件名不得含 `/`，不要按年、月或日期建立子目录。
- 用户要求处理 Inbox 时，先清点并阅读所有 `inbox/` 下 `status: inbox` 的 Markdown 文件，再逐条分析。
- 只在实际处理期间将状态改为 `analyzing`；完成整理后改为 `processed`。低价值内容经用户要求或认可后改为 `archived`。
- 逐条打开原始链接；需要核实外部信息时优先查阅项目、论文或文章的一手来源。清楚区分收藏原文、已核实事实和分析判断；无法核实的字段标为“待核实”，不得根据链接标题臆测内容。
- 有价值的内容按类型在 `robotics/`、`llm/`、`papers/` 或 `tools/` 创建知识卡片；GitHub 项目使用 `templates/project.md`，X 内容使用 `templates/x-post.md`，论文或一般网页使用 `templates/research-note.md`。
- 每张卡片保留原始来源 URL 和 Inbox 记录路径；已核实事实尽量附直接证据链接，分析判断明确标为判断或推论。
- 如果原始页面无法访问且 Inbox 记录没有足够正文，不要编造摘要或观点；将该条恢复为 `inbox` 并在最终结果中说明阻塞原因。
- 卡片完成后，将原 Inbox 记录移动到目标分类目录并更新状态；保留原始 URL 和备注。低价值内容保留在 Inbox 并标记为 `archived`，不要删除收藏。
- 只有用户要求时才在 `reports/` 创建日报或跨项目比较报告。

## 分类

- 机器人、VLA、ROS、Isaac、机器人强化学习和控制：`robotics/`
- LLM、Agent、Transformer、RAG 和 MCP：`llm/`
- 论文、预印本和研究文章：`papers/`
- 通用软件、库和开发工具：`tools/`
- 跨类别内容放到最贴近其主要贡献的目录，并在卡片中注明关联类别。

## 文件与回答

- Inbox Front Matter 使用 `type`、`status`、`created`；类型为 `github`、`x` 或 `web`。
- 使用 `templates/inbox.md` 作为采集格式起点。
- 标题与文件名保持简洁可读，知识卡片文件名使用小写 kebab-case。
- 查询时同时检查 Inbox 和分类目录，指出结论对应的文件与 URL，并标明不确定之处。
- iOS 设置细节以 [docs/ios-shortcut-setup.md](docs/ios-shortcut-setup.md) 为准；整理细节以 [docs/inbox-workflow.md](docs/inbox-workflow.md) 为准。
