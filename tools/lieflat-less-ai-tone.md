---
type: github
status: processed
created: 2026-10-10
record_kind: knowledge_card
card_id: lieflat-less-ai-tone
subcategory: "内容运营与创作者工具"
graph_include: true
summary: "Lieflat Less AI Tone 是基于中文对照语料整理的写作 Skill。项目报告用 629 篇文本、约 283 万字检验 26 项候选特征，再将部分特征转为信息守恒改写规则；语料不公开，结果无法由第三方完整复核。"
key_points:
  - 作者报告 26 项候选特征中有 11 项通过其判定标准；结果未独立复核。
  - Skill 只处理明确命中的表达问题，要求保留信息、观点、条件和限定。
  - 仓库提供复算脚本，但完整语料不公开；本次未运行脚本。
repositories:
  - https://github.com/larashero3-dotcom/lieflat-less-ai-tone
archive_manifests:
  - storage/repositories/larashero3-dotcom/lieflat-less-ai-tone/versions/27d29232f10124db904ca9c0536d0b67cb3b2833/manifest.json
discovery_urls:
  - https://github.com/larashero3-dotcom/lieflat-less-ai-tone
---

# Lieflat Less AI Tone：中文写作风格分析与改写 Skill

## 项目要点

Lieflat Less AI Tone 将中文写作风格研究与文本编辑 Skill 放在一起：研究部分检验哪些语言特征在对照语料中可观察，Skill 部分只按列出的规则处理命中的句式。输入可以是自有中文文本，结果是测量记录或保留原意的编辑稿；规则和研究结论的边界见下文。

该研究按文本来源建立对照语料，检验标点、句式和篇章衔接等候选特征，并描述分句、分段、分母选择、阈值设定和算子抽样检查方法。报告称 11 项特征达到其判定标准，也记录了早期测量失误及修正。完整语料因版权与隐私原因未公开，第三方无法直接复核统计数值。

仓库提供 `SKILL.md` 和复算脚本。项目的改写规则仅处理其列出的特征，要求保留原文信息、观点和限定，并避免添加原文没有的细节；未命中规则的文本应保留。脚本可由使用者替换为自有语料复算，但本次未执行。

## 核实结果

- 固定版本根目录的 `LICENSE` 为 MIT。
- 完整语料因版权与隐私原因未公开，第三方无法复核数据；统计结论因此缺少独立验证。
- 项目的语料规模、特征频率和研究发现均为项目自述，未独立验证或复算。

## 判断

它将一项中文写作风格研究与可调用的文本改写规则放在同一仓库，适合作为研究方法与编辑工具之间衔接的案例。由于完整语料不可获得，引用具体数值或结论时，应注明这是项目报告结果，不能当作已独立复核的普遍规律。

## 限制

- 未运行仓库脚本，未使用自有语料复算频率。
- 完整语料不公开，研究样本选择、文本授权、分类与清洗过程不能由本次归档独立检查。
- 项目公布的统计显著性、测量结果和对五个模型的比较均未独立验证；模型版本变化也可能影响结果。
- Skill 对不同文本、模型和写作任务的实际改写质量未测试。

## 相关项目

- 可作为中文写作风格量化、AI 文本编辑和研究结论转化为可执行规则的案例；使用时应把公开结论视为待复核的来源陈述。

## 来源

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
