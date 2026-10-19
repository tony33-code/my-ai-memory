---
type: github
status: processed
created: 2026-10-02
record_kind: knowledge_card
card_id: patent-disclosure-skill
graph_include: true
summary: >-
  该 GitHub 仓库自述提供面向 Agent Skills 的中文专利工作流，覆盖专利交底、申请文件草拟、公开专利解读和专利地图，并包含脚本、子技能及文档产出流程。当前归档版本未在本机运行验证。
key_points:
  - "范围包括发明、实用新型、外观设计以及公开专利分析。"
  - "仓库还描述图片/CAD、Mermaid 图和 Word 输出等辅助流程。"
  - "功能与安装说明来自固定 commit 的 README 和 Skill 文件，不代表运行验证。"
repositories:
  - https://github.com/handsomestwei/patent-disclosure-skill
archive_manifests:
  - storage/repositories/handsomestwei/patent-disclosure-skill/versions/6935a14d342ed9c7a07440c999d1b7bf1852a701/manifest.json
---

# 中国专利.skill：专利交底与解读工作流

## Overview

仓库自述这是一个面向 Agent Skills 的中文专利工作流，覆盖发明/实用新型/外观设计交底书、申请文件草拟、公开专利解读与专利地图；还包含图片/CAD 处理、Mermaid 图和 Word 输出流程。它不是单一提示词，而是由根级 SKILL.md、子技能、脚本和逐步 prompts 组成。

## Category

LLM / Agent

## Source

- Project: https://github.com/handsomestWei/patent-disclosure-skill
- Capture record: `llm/2026-10-02-215400-github-handsomestwei-patent-disclosure-skill.md`
- Reviewed: 2026-10-15; repository README and available project/license documentation.
- Archive reviewed: 2026-10-16；已保存 Git 镜像，commit `6935a14d342ed9c7a07440c999d1b7bf1852a701`，完整性清单为 `storage/repositories/handsomestwei/patent-disclosure-skill/versions/6935a14d342ed9c7a07440c999d1b7bf1852a701/manifest.json`。未安装或运行项目。

## README Summary

以下为归档版本 [README 自述](https://github.com/handsomestWei/patent-disclosure-skill/blob/6935a14d342ed9c7a07440c999d1b7bf1852a701/README.md)，不代表功能已经过本机运行验证。

- 定位与功能：专利点挖掘、交底书与申请文件编写、公开专利检索和通俗解读，也覆盖地图探索与审查答复辅助。
- 输入输出：介绍从设计文档、代码、结构图和 CAD 等材料整理交底书，展示 Markdown、可编辑 Word 和图表产物；示例与结果截图属于项目展示。
- 知识整理：介绍将专利解读笔记和关系写入 Obsidian，结合双链、Canvas、图谱和 Bases 形成个人专利知识库。
- 安装入口：根 README 链接 [INSTALL.md](https://github.com/handsomestWei/patent-disclosure-skill/blob/6935a14d342ed9c7a07440c999d1b7bf1852a701/INSTALL.md) 与 [SKILL.md](https://github.com/handsomestWei/patent-disclosure-skill/blob/6935a14d342ed9c7a07440c999d1b7bf1852a701/SKILL.md)，具体环境和步骤需要按安装说明配置。
- 限制：README 的功能和效果描述不能作为本机可用性、专利质量或法律结论的证明；本次只完成归档和阅读。

## Graph Relations

以下关系由 Codex 根据 README 的项目自述整理；LightRAG 直接接收这些关系并建立嵌入索引，不再调用生成模型二次抽取。

```knowledge-graph
{
  "nodes": [
    {"id": "project:handsomestwei/patent-disclosure-skill", "label": "中国专利.skill", "type": "project"},
    {"id": "concept:patent-disclosure", "label": "专利交底书", "type": "concept"},
    {"id": "tool:obsidian", "label": "Obsidian", "type": "tool"},
    {"id": "concept:agent-skills", "label": "Agent Skills", "type": "concept"}
  ],
  "edges": [
    {"source": "project:handsomestwei/patent-disclosure-skill", "target": "concept:patent-disclosure", "relation": "辅助编写", "status": "source_claim", "evidence": "https://github.com/handsomestWei/patent-disclosure-skill/blob/6935a14d342ed9c7a07440c999d1b7bf1852a701/README.md"},
    {"source": "project:handsomestwei/patent-disclosure-skill", "target": "tool:obsidian", "relation": "解读笔记入库", "status": "source_claim", "evidence": "https://github.com/handsomestWei/patent-disclosure-skill/blob/6935a14d342ed9c7a07440c999d1b7bf1852a701/README.md"},
    {"source": "project:handsomestwei/patent-disclosure-skill", "target": "concept:agent-skills", "relation": "采用技能组织方式", "status": "source_claim", "evidence": "https://github.com/handsomestWei/patent-disclosure-skill/blob/6935a14d342ed9c7a07440c999d1b7bf1852a701/README.md"}
  ]
}
```

## Technology

- Python 3.9+；安装说明列出 python-docx、Playwright，并使用本机 Chrome/Edge 渲染图表或执行检索；支持 Claude Code、Cursor 等 Agent Skills 布局。仓库 LICENSE 为 MIT。

## Architecture

- 发明交底、申请文件、专利阅读和专利地图分成子技能；默认发明交底流程会输出 Markdown/Word，并把查新、框图渲染和迭代分步执行。具体工具路径和依赖见仓库 INSTALL.md 与 SKILL.md。

## Relation To My Research

- 可作为 Codex/其他 Agent 的结构化写作工具参考；与我的 AI Inbox 直接关联较低，但可复用“分步骤、产物明确、可追溯”的技能组织方式。

## Evaluation

中。工作流范围广，且安装说明具体，适合先挑一个小样例评估文档产出质量。专利新颖性、权利要求和审查答复属于专业法律/技术判断，模型生成不能替代专利代理师或官方检索核验；本次只核对仓库材料，未安装运行。

## Next Action

- [ ] 先阅读 INSTALL.md 和目标子技能的 SKILL.md；若用于真实申请，选一个脱敏样例并由专业人员审阅。
