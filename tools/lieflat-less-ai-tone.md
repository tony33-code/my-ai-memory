---
type: github
status: processed
created: 2026-10-10
record_kind: knowledge_card
card_id: lieflat-less-ai-tone
subcategory: "内容运营与创作者工具"
graph_include: true
summary: >-
  Lieflat Less AI Tone 是基于中文对照语料研究整理的写作 Skill。固定 commit 的 README 自述以 629 篇文本、约 283 万字检验 26 项候选特征，并将部分特征转为受信息守恒约束的改写规则；语料因版权与隐私不公开，统计结果无法由第三方直接复核。
key_points:
  - "固定归档 commit 为 27d29232f10124db904ca9c0536d0b67cb3b2833；Git 镜像 246,695 字节，保留 13 个提交。"
  - "README 自述语料包含 300 篇模型生成文本和 329 篇人类文本，共 2,826,972 汉字；26 项候选特征中 11 项通过其判定标准。"
  - "项目包含改写 Skill 与复算脚本；README 承认完整语料不公开，结果缺少第三方直接复核条件。"
  - "固定版本 LICENSE 为 MIT，归档清单无警告且无子模块；本次未运行脚本或复算研究结果。"
repositories:
  - https://github.com/larashero3-dotcom/lieflat-less-ai-tone
archive_manifests:
  - storage/repositories/larashero3-dotcom/lieflat-less-ai-tone/versions/27d29232f10124db904ca9c0536d0b67cb3b2833/manifest.json
discovery_urls:
  - https://github.com/larashero3-dotcom/lieflat-less-ai-tone
---

# Lieflat Less AI Tone：中文写作风格分析与改写 Skill

## Overview

固定版本 README 将该项目描述为用语言学和语料统计研究中文“AI 味”，并把部分测量结果整理为写作改写 Skill。研究摘要称其比较 300 篇模型生成文本与 329 篇人类公开文本，共 629 篇、2,826,972 个汉字；对 26 项候选特征进行检验，其中 11 项达到作者设定的区分标准。以上统计均为 README 自述，完整语料未公开，未作独立复算。

## Category

软件与开发工具 / 内容运营与创作者工具

## Source

- Repository: https://github.com/larashero3-dotcom/lieflat-less-ai-tone
- Discovery URL: https://github.com/larashero3-dotcom/lieflat-less-ai-tone
- Capture record: `tools/2026-10-10-015200-github-larashero3-dotcom-lieflat-less-ai-tone.md`
- Archived code: `storage/repositories/larashero3-dotcom/lieflat-less-ai-tone/mirror.git`
- Captured commit: `27d29232f10124db904ca9c0536d0b67cb3b2833`
- README: https://github.com/larashero3-dotcom/lieflat-less-ai-tone/blob/27d29232f10124db904ca9c0536d0b67cb3b2833/README.md
- License: https://github.com/larashero3-dotcom/lieflat-less-ai-tone/blob/27d29232f10124db904ca9c0536d0b67cb3b2833/LICENSE
- Archive manifest: `storage/repositories/larashero3-dotcom/lieflat-less-ai-tone/versions/27d29232f10124db904ca9c0536d0b67cb3b2833/manifest.json`
- Checked: 2026-10-20; manifest reports complete, with no warnings or submodules. Mirror size is 246,695 bytes and history contains 13 commits; history is retained under the 100,000,000-byte threshold.
- Access: fixed-commit README, research description, scripts and code mirror are available; scripts were not run and findings were not independently reproduced.

## Repository Description

README 自述研究按文本来源建立对照语料，检验标点、句式和篇章衔接等候选特征，并描述分句、分段、分母选择、阈值设定和算子抽样检查方法。README 报告 11 项特征达到其判定标准，并记录早期测量失误及修正。它同时声明完整语料因版权与隐私原因未公开，第三方无法直接复核统计数值。

仓库提供 `SKILL.md` 和复算脚本。README 描述的改写规则仅处理其列出的特征，要求保留原文信息、观点和限定，并避免添加原文没有的细节；未命中规则的文本应保留。脚本可由使用者替换为自有语料复算，但本次未执行。

## Verified Facts

- 固定 commit 为 `27d29232f10124db904ca9c0536d0b67cb3b2833`。归档 manifest 标记 `complete: true`，`warnings` 与 `submodules` 均为空。
- Git 镜像大小为 246,695 字节，共 13 个提交；低于 100,000,000 字节阈值，因此保留历史。
- 固定版本根目录的 `LICENSE` 为 MIT。
- README 明确说明语料因版权与隐私原因未公开，第三方不能直接复核完整数据；这限制了其统计结论的独立验证。
- README 中的语料规模、特征频率和研究发现均为项目自述，本卡片未独立验证或复算。

## Analysis

它将一项中文写作风格研究与可调用的文本改写规则放在同一仓库，适合作为研究方法与编辑工具之间衔接的案例。由于完整语料不可获得，引用具体数值或结论时应注明来自 README 自述，不能将其表述为已独立复核的普遍规律。

## Unknowns and Limits

- 未运行仓库脚本，未使用自有语料复算频率。
- 完整语料不公开，研究样本选择、文本授权、分类与清洗过程不能由本次归档独立检查。
- README 报告的统计显著性、测量结果和对五个模型的比较均未独立验证；模型版本变化也可能影响结果。
- Skill 对不同文本、模型和写作任务的实际改写质量未测试。

## Relation To My Research

- 可作为中文写作风格量化、AI 文本编辑和研究结论转化为可执行规则的案例；使用时应把公开结论视为待复核的来源陈述。

## Research Value and Risks

参考价值中等。其方法说明包含分母选择、算子检查和错误修正过程，值得作为方法设计参考；主要风险是缺少可公开复核的完整语料，不能仅凭报告数值建立强结论。

## Next Action

- [ ] 若需要评估改写效果，使用获准的自有文本，先运行脚本复算并记录样本、切分与分母设置，再检查规则是否改变原意或限定条件。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:larashero3-dotcom/lieflat-less-ai-tone", "label": "Lieflat Less AI Tone", "type": "project"},
    {"id": "concept:chinese-ai-writing-style", "label": "中文 AI 写作风格研究", "type": "concept"},
    {"id": "dataset:lieflat-comparison-corpus", "label": "项目自述的中文生成与人类文本对照语料", "type": "dataset"},
    {"id": "feature:information-preserving-rewrite", "label": "信息守恒的文本改写规则", "type": "feature"},
    {"id": "license:mit", "label": "MIT License", "type": "license"}
  ],
  "edges": [
    {"source": "project:larashero3-dotcom/lieflat-less-ai-tone", "target": "concept:chinese-ai-writing-style", "relation": "README 将项目描述为研究中文 AI 文风并提供相应改写 Skill", "status": "source_claim", "evidence": "https://github.com/larashero3-dotcom/lieflat-less-ai-tone/blob/27d29232f10124db904ca9c0536d0b67cb3b2833/README.md"},
    {"source": "project:larashero3-dotcom/lieflat-less-ai-tone", "target": "dataset:lieflat-comparison-corpus", "relation": "README 自述使用 300 篇模型文本和 329 篇人类文本进行对照，并声明完整语料因版权与隐私原因不公开", "status": "source_claim", "evidence": "https://github.com/larashero3-dotcom/lieflat-less-ai-tone/blob/27d29232f10124db904ca9c0536d0b67cb3b2833/README.md"},
    {"source": "project:larashero3-dotcom/lieflat-less-ai-tone", "target": "feature:information-preserving-rewrite", "relation": "README 自述改写规则要求仅处理指定特征并保持原文信息与限定", "status": "source_claim", "evidence": "https://github.com/larashero3-dotcom/lieflat-less-ai-tone/blob/27d29232f10124db904ca9c0536d0b67cb3b2833/README.md"},
    {"source": "project:larashero3-dotcom/lieflat-less-ai-tone", "target": "license:mit", "relation": "固定版本 LICENSE 标明 MIT License", "status": "verified", "evidence": "https://github.com/larashero3-dotcom/lieflat-less-ai-tone/blob/27d29232f10124db904ca9c0536d0b67cb3b2833/LICENSE"}
  ]
}
```
