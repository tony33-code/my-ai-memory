---
type: github
status: processed
created: 2026-11-03
record_kind: knowledge_card
card_id: marble-skill-taxonomy
subcategory: 教育数据与课程图谱
graph_include: true
summary: Marble Skill Taxonomy 将小学阶段的学习内容整理为微主题、先修关系图和课程标准映射组成的开放数据集。
key_points:
- 固定提交的数据清单报告 1,861 个主题、4,003 条先修边、17 个课程来源及 7,743 项标准预期。
- 教学研究数据有 1,049 条；数据清单与 JSON 覆盖字段统计有 812 个主题尚无研究记录。
- 数据库采用 ODbL，内容采用 CC BY-SA 4.0。
repositories:
- https://github.com/withmarbleapp/os-taxonomy
archive_manifests:
- storage/repositories/withmarbleapp/os-taxonomy/versions/9744ec56a1fc8eb217d372a9f1fac45b706e9635/manifest.json
discovery_urls:
- https://github.com/withmarbleapp/os-taxonomy
---

# Marble Skill Taxonomy：小学课程知识图谱

## 项目要点

Marble Skill Taxonomy 是面向小学阶段的课程知识数据集，用“微主题”表示可教授的技能，并把主题之间的先修关系、课程标准映射、领域摘要与教学研究资料组织成可读取的数据。它适合为课程浏览、先修路径规划或教育软件提供基础数据；本身不是授课平台，也不能据课程映射判定学生已掌握相应标准。仓库提供 JSON、schema 和数据清单，便于检查字段和追溯内容来源。[README](https://github.com/withmarbleapp/os-taxonomy/blob/9744ec56a1fc8eb217d372a9f1fac45b706e9635/README.md)

使用时按学科或主题读取 JSON，再查看其先修连接和课程来源；可以据此整理学习顺序或在自己的工具中展示知识图谱。

## 限制

- 教学研究覆盖不完整。README 前部及 data/manifest.json 报告 812 个主题没有研究记录；README 后部另有一处写成 809。此卡采用固定提交数据清单和 teaching-research.json 中一致的 812，并保留该文档内部差异。
- README 明确指出课程链接不证明某项标准已被完整覆盖或学生已掌握。数据结构和内容均为项目发布方维护，本机没有进行教学效果或课程覆盖的独立评估。
- LICENSE 对数据库采用 ODbL；LICENSE-CONTENT 对内容采用 CC BY-SA 4.0，使用前应分别核对两类许可。

## 来源

- Repository: https://github.com/withmarbleapp/os-taxonomy
- Discovery URL: https://github.com/withmarbleapp/os-taxonomy
- Capture record: tools/2026-11-03-113652-github-os-taxonomy.md
- Archived code: storage/repositories/withmarbleapp/os-taxonomy/
- Commit: 9744ec56a1fc8eb217d372a9f1fac45b706e9635
- README: https://github.com/withmarbleapp/os-taxonomy/blob/9744ec56a1fc8eb217d372a9f1fac45b706e9635/README.md
- Data manifest: https://github.com/withmarbleapp/os-taxonomy/blob/9744ec56a1fc8eb217d372a9f1fac45b706e9635/data/manifest.json
- Database license: https://github.com/withmarbleapp/os-taxonomy/blob/9744ec56a1fc8eb217d372a9f1fac45b706e9635/LICENSE
- Content license: https://github.com/withmarbleapp/os-taxonomy/blob/9744ec56a1fc8eb217d372a9f1fac45b706e9635/LICENSE-CONTENT
- Archive manifest: storage/repositories/withmarbleapp/os-taxonomy/versions/9744ec56a1fc8eb217d372a9f1fac45b706e9635/manifest.json
- Checked: 2026-11-03; complete fixed-commit tree has 189 files (61,864,174 blob bytes), verified against GitHub tree/blob hashes. Only this commit is retained; Git history was not downloaded.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:withmarbleapp/os-taxonomy", "label": "Marble Skill Taxonomy", "type": "project"},
    {"id": "data:micro-topic-taxonomy", "label": "小学阶段微主题分类", "type": "dataset"},
    {"id": "graph:learning-prerequisites", "label": "学习先修关系图", "type": "graph"},
    {"id": "license:odbl", "label": "Open Database License", "type": "license"},
    {"id": "license:cc-by-sa-4.0", "label": "Creative Commons BY-SA 4.0", "type": "license"}
  ],
  "edges": [
    {"source": "project:withmarbleapp/os-taxonomy", "target": "data:micro-topic-taxonomy", "relation": "Data manifest reports 1,861 topics across nine subjects", "status": "source_claim", "evidence": "https://github.com/withmarbleapp/os-taxonomy/blob/9744ec56a1fc8eb217d372a9f1fac45b706e9635/data/manifest.json"},
    {"source": "project:withmarbleapp/os-taxonomy", "target": "graph:learning-prerequisites", "relation": "Data manifest reports 4,003 prerequisite edges", "status": "source_claim", "evidence": "https://github.com/withmarbleapp/os-taxonomy/blob/9744ec56a1fc8eb217d372a9f1fac45b706e9635/data/manifest.json"},
    {"source": "project:withmarbleapp/os-taxonomy", "target": "license:odbl", "relation": "LICENSE applies ODbL to the database", "status": "source_claim", "evidence": "https://github.com/withmarbleapp/os-taxonomy/blob/9744ec56a1fc8eb217d372a9f1fac45b706e9635/LICENSE"},
    {"source": "project:withmarbleapp/os-taxonomy", "target": "license:cc-by-sa-4.0", "relation": "LICENSE-CONTENT applies CC BY-SA 4.0 to content", "status": "source_claim", "evidence": "https://github.com/withmarbleapp/os-taxonomy/blob/9744ec56a1fc8eb217d372a9f1fac45b706e9635/LICENSE-CONTENT"}
  ]
}
```
