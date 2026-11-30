---
record_kind: topic_summary
reader_include: true
checked: 2026-11-30
summary: >-
  对照本地知识 API、笔记时间线、单文件 Agent 记忆和课程知识图谱，按资料形态与检索目标选择。
related_cards:
  - llm/private-gpt.md
  - tools/memos.md
  - tools/memvid.md
  - tools/marble-skill-taxonomy.md
---

# 知识记忆、检索与结构化图谱

这些项目都围绕“让资料可持续查用”，但存储对象不同：应用后端处理文档摄取和检索，笔记服务管理人工记录，Agent 记忆层强调追加与时间回溯，课程图谱则用先修关系组织教学概念。

| 资料形态 | 代表项目 | 选型问题 |
| --- | --- | --- |
| 自托管 AI 应用和文档检索 API | [PrivateGPT](../llm/private-gpt.md) | 是否需要文件摄取、向量检索、引用、工具和 MCP 连接器 |
| 人工维护的 Markdown 笔记时间线 | [Memos](../tools/memos.md) | 是否需要标签、分享、剪藏和 API/MCP 接口 |
| 面向 Agent 的单文件记忆和时间查询 | [Memvid](../tools/memvid.md) | 是否需要追加写入、状态回看和便携式单文件存储 |
| 课程目标、先修关系和标准映射 | [Marble Skill Taxonomy](../tools/marble-skill-taxonomy.md) | 是否要消费结构化教育数据，而不是自由文本问答 |

搭建时先确定数据源、更新方式和引用要求，再决定“笔记库—检索层—Agent 上下文”如何连接。检索结果需要能回到原始记录；导入成功不等于索引正确，也不等于生成的答案已核实。

**证据范围**　2026-11-30 核对上述四张正式卡片及项目说明。本文对产品层次的归纳基于各自卡片，不表示这些项目已经互通或做过同环境对比。
