---
type: github
status: processed
created: 2026-10-25
record_kind: knowledge_card
card_id: humanizer-zh
subcategory: 开发与设计参考
graph_include: true
summary: 面向 Agent 的中文编辑指导，用于删减空话和重复表达，同时保留事实、归因、不确定性与原文语气；不做作者身份检测。
key_points:
  - 31 项检查点用于发现模板化表达，不是机械替换的词语黑名单。
  - 不得补造信息、强化结论或删掉原文的条件、范围和归因。
  - 可通过 npx、Git 克隆或手动复制安装；本次未运行，效果未验证。
repositories:
- https://github.com/op7418/Humanizer-zh
- https://github.com/op7418/humanizer-zh
archive_manifests:
- storage/repositories/op7418/humanizer-zh/versions/f4518a8eab97b8bfebc66a89d34320a89bef6930/manifest.json
discovery_urls:
- https://github.com/op7418/Humanizer-zh
---

# Humanizer-zh：中文文本编辑 skill

## 项目要点

Humanizer-zh 是用于中文文本审阅与编辑的 Skill，针对套话、句式节奏、夸张表达、排版和语言习惯给出修改建议。使用者提供草稿后，Skill 按规则检查并改写确有问题的句子；原意清楚或没有命中问题时应保留原文，不追求把所有句子都改一遍。

安装方式包括 `npx skills add`、Git 克隆和手动复制。编辑规则要求保留否定、条件、归因、范围和时间；原文清楚时不必改，也不机械删除排比、破折号或连接词。

检查项覆盖套话、句式节奏、夸大表达、排版和中文习惯。仓库附有示例和结构检查脚本，本机未运行。

## 核实结果

- 项目文档提到参考了 blader/humanizer、Humanizer-zh 的 PR #39/#34、stop-slop 等资料；引用材料的许可兼容性未独立审查。
- 仓库声明使用 MIT License。

## 判断

它把文本润色要求整理成 Agent 可执行的检查清单，重点是删减空话而不改变事实、语气或作者立场。它是编辑工具，不检测 AI 作者身份，也不能鉴定来源。

## 限制

- 未在本机安装 skill、调用 Agent 或运行结构检查脚本。
- 项目的有限案例不能证明对所有模型、文体或语言场景都有效。
- 未独立审查上游参考项目和引用材料的许可关系。

## 相关项目

- 两个项目都关注中文文本编辑，但仓库和实现相互独立。

## 来源

- Repository: https://github.com/op7418/Humanizer-zh
- Discovery URL: https://github.com/op7418/Humanizer-zh
- Capture record: tools/2026-10-25-155700.md
- Archived code: storage/repositories/op7418/humanizer-zh/mirror.git
- Captured commit: f4518a8eab97b8bfebc66a89d34320a89bef6930
- README: https://github.com/op7418/Humanizer-zh/blob/f4518a8eab97b8bfebc66a89d34320a89bef6930/README.md
- Checked: 2026-10-28; manifest 标记 complete，无警告、子模块
- Access: 固定 commit 和根 README 已归档；未安装或运行 skill

## Knowledge Graph

~~~knowledge-graph
{
  "nodes": [
    {"id": "project:op7418/humanizer-zh", "label": "Humanizer-zh", "type": "project"},
    {"id": "skill:chinese-text-editing", "label": "中文文本编辑 skill", "type": "agent_skill"},
    {"id": "principle:factual-fidelity", "label": "事实与确定程度保真", "type": "principle"},
    {"id": "task:ai-authorship-detection", "label": "AI 作者身份检测", "type": "task"}
  ],
  "edges": [
    {"source": "project:op7418/humanizer-zh", "target": "skill:chinese-text-editing", "relation": "README 将项目定位为 Agent 编辑指导", "status": "source_claim", "evidence": "https://github.com/op7418/Humanizer-zh/blob/f4518a8eab97b8bfebc66a89d34320a89bef6930/README.md"},
    {"source": "skill:chinese-text-editing", "target": "principle:factual-fidelity", "relation": "README 要求保留事实和确定程度", "status": "source_claim", "evidence": "https://github.com/op7418/Humanizer-zh/blob/f4518a8eab97b8bfebc66a89d34320a89bef6930/README.md"},
    {"source": "project:op7418/humanizer-zh", "target": "task:ai-authorship-detection", "relation": "README 明确说明不用于作者身份检测", "status": "source_claim", "evidence": "https://github.com/op7418/Humanizer-zh/blob/f4518a8eab97b8bfebc66a89d34320a89bef6930/README.md"}
  ]
}
~~~
