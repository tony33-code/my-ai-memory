---
type: x
status: processed
created: 2026-10-15
record_kind: knowledge_card
card_id: chinese-novelist-skill
graph_include: true
summary: chinese-novelist-skill 是面向中文长篇小说的 Agent Skill。README 描述分阶段问答、偏好记忆、续写恢复、多
  Agent 协作和连贯性检查；未本机安装或评估写作质量。
key_points:
- 以 Skill 工作流组织设定、写作、续写和检查。
- README 提供 npx skills add 安装说明并声明 MIT。
- 字数和效果是项目示例，不能代表稳定质量。
repositories:
- https://github.com/PenglongHuang/chinese-novelist-skill
- https://github.com/penglonghuang/chinese-novelist-skill
archive_manifests:
- storage/repositories/penglonghuang/chinese-novelist-skill/versions/6a64a04651036aa519c6354a93d6e01d68a9c22a/manifest.json
discovery_urls:
- https://x.com/grgerwcwetwet/status/2110335300035899691?s=12
---

# Chinese Novelist Skill

## Overview

面向中文长篇小说创作的 Agent Skill。以下整理固定 commit README 的自述，不代表经过验证的写作质量。

## Source

- Repository: https://github.com/PenglongHuang/chinese-novelist-skill
- Discovery URL: https://x.com/grgerwcwetwet/status/2110335300035899691?s=12
- Inbox record: llm/2026-10-15-192519.md
- Captured commit: 6a64a04651036aa519c6354a93d6e01d68a9c22a
- README: https://github.com/PenglongHuang/chinese-novelist-skill/blob/6a64a04651036aa519c6354a93d6e01d68a9c22a/README.md
- Archive manifest: storage/repositories/penglonghuang/chinese-novelist-skill/versions/6a64a04651036aa519c6354a93d6e01d68a9c22a/manifest.json
- Checked: 2026-10-19; manifest 标记 complete

## Repository Description

README 描述分阶段问答、偏好记忆、暂停后续写、连续章节生成、子 Agent / Agent Teams 协作，以及字数和设定连贯性检查；示例章节约 3,000–5,000 字。README 给出 npx skills add 安装方式并声明 MIT。[固定 README](https://github.com/PenglongHuang/chinese-novelist-skill/blob/6a64a04651036aa519c6354a93d6e01d68a9c22a/README.md)。

## Analysis

阶段化整理设定和偏好、保留续写状态、再做连贯性检查，可把长篇写作拆为 Agent 流程。实际效果依赖模型、上下文管理和人工编辑。

## Unknowns and Limits

未安装或运行；示例字数与记忆、连贯性能力未独立评估。Agent Teams 可用性依赖宿主工具。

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
