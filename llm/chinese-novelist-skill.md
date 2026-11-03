---
type: x
status: processed
created: 2026-10-15
record_kind: knowledge_card
card_id: chinese-novelist-skill
graph_include: true
summary: "chinese-novelist-skill 是用于中文长篇小说创作的 Agent Skill，提供设定整理、续写恢复和章节连贯性检查；写作质量未评估。"
key_points:
- "工作流包含分阶段问答、偏好记忆、章节生成、多 Agent 协作和设定检查。"
- "可通过 npx skills add 安装，许可为 MIT。"
- "示例篇幅约 3,000–5,000 字，不代表稳定生成质量。"
repositories:
- https://github.com/PenglongHuang/chinese-novelist-skill
- https://github.com/penglonghuang/chinese-novelist-skill
archive_manifests:
- storage/repositories/penglonghuang/chinese-novelist-skill/versions/6a64a04651036aa519c6354a93d6e01d68a9c22a/manifest.json
discovery_urls:
- https://x.com/grgerwcwetwet/status/2110335300035899691?s=12
---

# Chinese Novelist Skill

## 项目要点

Chinese Novelist Skill 面向长篇中文小说写作，把构思访谈、偏好记录、设定维护和连续章节起草组织成一个 Agent 工作流。输入是故事构想与写作偏好，Skill 先逐步询问，再生成可继续编辑的章节并检查字数和设定连贯性；具体能力和安装命令如下。

项目介绍分阶段问答、偏好记忆、暂停后续写、连续章节生成、子 Agent / Agent Teams 协作，以及字数和设定连贯性检查；示例章节约 3,000–5,000 字。项目提供 npx skills add 安装方式并声明 MIT。[固定 README](https://github.com/PenglongHuang/chinese-novelist-skill/blob/6a64a04651036aa519c6354a93d6e01d68a9c22a/README.md)。

## 判断

阶段化整理设定和偏好、保留续写状态、再做连贯性检查，可把长篇写作拆为 Agent 流程。实际效果依赖模型、上下文管理和人工编辑。

## 限制

未安装或运行；示例字数与记忆、连贯性能力未独立评估。Agent Teams 可用性依赖宿主工具。

## 来源

- Repository: https://github.com/PenglongHuang/chinese-novelist-skill
- Discovery URL: https://x.com/grgerwcwetwet/status/2110335300035899691?s=12
- Inbox record: llm/2026-10-15-192519.md
- Captured commit: 6a64a04651036aa519c6354a93d6e01d68a9c22a
- README: https://github.com/PenglongHuang/chinese-novelist-skill/blob/6a64a04651036aa519c6354a93d6e01d68a9c22a/README.md
- Archive manifest: storage/repositories/penglonghuang/chinese-novelist-skill/versions/6a64a04651036aa519c6354a93d6e01d68a9c22a/manifest.json
- Checked: 2026-10-19; manifest 标记 complete

## Knowledge Graph

```knowledge-graph
{
  "nodes":[
    {"id":"project:penglonghuang/chinese-novelist-skill","label":"Chinese Novelist Skill","type":"project"},
    {"id":"concept:agent-skills","label":"Agent Skills","type":"concept"},
    {"id":"topic:chinese-long-form-writing","label":"中文长篇写作","type":"topic"}
  ],
  "edges":[
    {"source":"project:penglonghuang/chinese-novelist-skill","target":"concept:agent-skills","relation":"以 Agent Skill 形式提供写作工作流","status":"source_claim","evidence":"https://github.com/PenglongHuang/chinese-novelist-skill/blob/6a64a04651036aa519c6354a93d6e01d68a9c22a/README.md"},
    {"source":"project:penglonghuang/chinese-novelist-skill","target":"topic:chinese-long-form-writing","relation":"面向中文长篇小说创作","status":"source_claim","evidence":"https://github.com/PenglongHuang/chinese-novelist-skill/blob/6a64a04651036aa519c6354a93d6e01d68a9c22a/README.md"}
  ]
}
```
