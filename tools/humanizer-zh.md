---
type: github
status: processed
created: 2026-10-25
record_kind: knowledge_card
card_id: humanizer-zh
subcategory: 开发与设计参考
graph_include: true
summary: 一份面向 Agent 的中文文本编辑 skill，强调删减空话并保留事实、语气、归因和不确定性。
key_points:
- README 明确说明它是编辑指导，不是作者身份检测器，也不保证通过 AI 检测器。
- 规则覆盖中文表达问题，并要求不得补造数据、来源或作者经历。
- 仓库 README 提供安装说明和有限文本案例；本次未运行其脚本或验证效果。
repositories:
- https://github.com/op7418/Humanizer-zh
- https://github.com/op7418/humanizer-zh
archive_manifests:
- storage/repositories/op7418/humanizer-zh/versions/f4518a8eab97b8bfebc66a89d34320a89bef6930/manifest.json
discovery_urls:
- https://github.com/op7418/Humanizer-zh
---

# Humanizer-zh：中文文本编辑 skill

## Overview

固定版本 README 将 Humanizer-zh 描述为由 Agent 读取执行的中文编辑指导，用于处理已有文章、评论和文档中的空话、重复及模板化表达。项目强调保留事实、确定程度和作者声音；它不是独立检测程序，也不证明文本作者身份或保证绕过任何检测器。

## Category

通用软件 / Agent 开发工具

## Source

- Repository: https://github.com/op7418/Humanizer-zh
- Discovery URL: https://github.com/op7418/Humanizer-zh
- Capture record: tools/2026-10-25-155700.md
- Archived code: storage/repositories/op7418/humanizer-zh/mirror.git
- Captured commit: f4518a8eab97b8bfebc66a89d34320a89bef6930
- README: https://github.com/op7418/Humanizer-zh/blob/f4518a8eab97b8bfebc66a89d34320a89bef6930/README.md
- Checked: 2026-10-28; manifest 标记 complete，无警告、子模块
- Access: 固定 commit 和根 README 已归档；未安装或运行 skill

## Repository Description

README 自述该 skill 可通过 npx skills add、Git 克隆或手动复制安装。其规则要求保留否定、条件、归因、范围和时间，不机械删除排比、破折号或连接词；原文清楚时允许不改。

README 列出 31 个检查点，并将规则分为表达铺垫、节奏、拔高、排版、聊天残留和中文补充检查。测试说明列出 18 个短文本案例、一个 Markdown 文件样例和结构检查脚本；这些是 README 对项目内容的描述，本次没有运行测试。

## Verified Facts

- 固定 commit 为 f4518a8eab97b8bfebc66a89d34320a89bef6930；归档 manifest 报告 complete，包含根 README 和 tests/README.md。
- README 指出该项目来源参考了 blader/humanizer、Humanizer-zh 的 PR #39/#34、stop-slop 等项目或资料；这是仓库自述的来源说明。
- README 声称仓库遵循 MIT License；本卡没有独立审查所有引用材料或许可兼容性。

## Analysis

它的主要价值是把文本润色约束写成可供 Agent 使用的编辑清单，特别强调不要为了“更自然”而改变事实、确定性或作者立场。README 同时限定了它的作用范围：这是写作编辑流程，不是 AI 文本检测或来源鉴定方法。

## Unknowns and Limits

- 未在本机安装 skill、调用 Agent 或运行结构检查脚本。
- README 中的有限案例不能证明对所有模型、文体或语言场景都有效。
- 未独立审查上游参考项目和引用材料的许可关系。

## Relation To My Research

- 与 tools/lieflat-less-ai-tone.md 的减少模板化表达主题相近，但本卡对应独立 GitHub skill。

## Research Value and Risks

中等参考价值：可作为 Agent 文本编辑约束的实例，尤其适合研究事实保真和语气保留。不能把“降低 AI 味”解释为证明作者身份、规避检测或保证写作效果。

## Next Action

- [ ] 如需采用，先在副本上用不同文体检查事实、语气和不确定性是否被保留。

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
