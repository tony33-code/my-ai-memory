# My AI Memory 工作约定

本仓库以 Markdown 和 Git 保存个人研究资料。V1 只采集 URL 并按用户请求整理；不要自行引入数据库、向量检索、自动摘要或联网抓取流程。

## 处理 Inbox

- 用户要求处理 Inbox 时，先列出并阅读所有 `inbox/` 下 `status: inbox` 的 Markdown 文件，再逐条分析。
- 把状态改为 `analyzing` 只用于正在执行的处理；处理完成后设为 `processed`，低价值且用户接受归档时设为 `archived`。
- 为有价值的收藏按类型在 `robotics/`、`llm/`、`papers/` 或 `tools/` 创建知识卡片；保留原始 URL、来源和可核实的证据。不要编造页面没有提供的信息。无法核实的字段写“待核实”。
- 知识卡片完成后，将原 Inbox 文件移动到目标分类目录并在 Front Matter 中更新状态；低价值内容留在 Inbox 并标记为 `archived`。不要删除收藏。
- 只有用户要求时才生成 `reports/` 日报或跨项目比较报告。
- 不要提交、推送或调用外部写入接口，除非用户明确要求。

## 分类

- 机器人、VLA、ROS、Isaac、机器人强化学习和控制：`robotics/`
- LLM、Agent、Transformer、RAG 和 MCP：`llm/`
- 论文、预印本和研究文章：`papers/`
- 通用软件、库和开发工具：`tools/`
- 跨类别内容放在最贴近其主要贡献的目录，并在卡片中注明关联类别。

## 知识卡片

使用 `templates/project.md` 作为 GitHub 项目卡片起点，`templates/x-post.md` 作为 X 内容卡片起点。标题和文件名简洁可读；文件名使用小写 kebab-case。回答查询时优先读取相关 Inbox 和分类卡片，并清楚区分收藏原文、来源事实和分析判断。
