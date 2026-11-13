---
type: github
status: processed
created: 2026-10-10
record_kind: knowledge_card
card_id: editorial-vision-studio
subcategory: "视觉设计与图片生成"
graph_include: true
summary: "Editorial Vision Studio 用结构化流程规划 AI 图片的视觉方向、版面和提示词，并支持生成后检查及系列风格延续。Skill 为 MIT；生图由宿主模型完成，效果未实测。"
key_points:
- "可把用途、视觉方向、构图和修正策略整理成生成提示词，并对结果评分、最多迭代三轮。"
- "提供 GPT Image、Flux、Ideogram 等模型适配器；生图仍依赖外部宿主工具。"
- "示例 presets 是风格选项，不代表系统默认视觉风格。"
repositories:
  - https://github.com/Yu-0312/editorial-vision-studio
archive_manifests:
  - storage/repositories/yu-0312/editorial-vision-studio/versions/efd81c23eef663f6b145ef1386a2c3f2ec4065c8/manifest.json
discovery_urls:
  - https://github.com/Yu-0312/editorial-vision-studio
---

# Editorial Vision Studio：AI 图像视觉规划 Skill

## 项目要点

Editorial Vision Studio 是帮助用户规划图像风格和构图的 Skill，目标是在生成前先明确视觉方向，再根据结果逐轮修正最明显的问题。输入可以是主题、参考图和目标用途；Skill 输出美术方向与生成指令，图像需交给外部生成工具制作。

`ivory postcard`、`vintage travel poster` 和 `papercraft diorama` 是独立预设。流程会按结果问题评分，优先修正最明显的一层，最多迭代三轮；固定色盘、字体和材质可用于延续系列作品。Skill 需显式调用，仓库本身不生成图像。

## 判断

可作为生成前整理视觉方向和系列规范的流程参考；成图质量与跨模型兼容性仍需用宿主工具验证。

## 限制

- 未安装 Skill，也未验证 Codex 中的调用体验。
- 未用宿主模型实测提示词遵循度与成图质量。
- 仓库之外的模型能力、可用性和费用不在源码归档范围内。

## 相关项目

- 可与 [Sweety Image Art Direction](tools/sweety-image-art-direction.md) 配合参考：本项目侧重生成前的视觉方向与结构化提示词，Sweety 卡片侧重明确编辑目标及生成结果复查。此为基于两份项目 README 的分析。

## 来源

- Repository: https://github.com/Yu-0312/editorial-vision-studio
- Capture record: `tools/2026-10-10-020400-github-yu-0312-editorial-vision-studio.md`
- Archived code: `storage/repositories/yu-0312/editorial-vision-studio/mirror.git`
- Captured commit: `efd81c23eef663f6b145ef1386a2c3f2ec4065c8`
- README: https://github.com/Yu-0312/editorial-vision-studio/blob/efd81c23eef663f6b145ef1386a2c3f2ec4065c8/README.md
- English README: https://github.com/Yu-0312/editorial-vision-studio/blob/efd81c23eef663f6b145ef1386a2c3f2ec4065c8/README.en.md
- License: https://github.com/Yu-0312/editorial-vision-studio/blob/efd81c23eef663f6b145ef1386a2c3f2ec4065c8/LICENSE
- Archive manifest: `storage/repositories/yu-0312/editorial-vision-studio/versions/efd81c23eef663f6b145ef1386a2c3f2ec4065c8/manifest.json`
- Checked: 2026-10-21; manifest reports complete, with no warnings or submodules. Mirror size is 2,008,562 bytes and history contains 24 commits; history is retained under the 100,000,000-byte threshold.
- Access: fixed-commit code mirror, Chinese and English README files, and LICENSE are available. The Skill was not installed and image generation was not tested.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:yu-0312/editorial-vision-studio", "label": "Editorial Vision Studio", "type": "project"},
    {"id": "concept:editorial-visual-planning", "label": "编辑图像视觉规划", "type": "concept"},
    {"id": "feature:model-prompt-adapters", "label": "图像模型提示词适配器", "type": "feature"},
    {"id": "feature:visual-system-continuity", "label": "系列图像视觉系统延续", "type": "feature"},
    {"id": "license:mit", "label": "MIT License", "type": "license"},
    {"id": "project:threerocks/sweety-image-art-direction", "label": "Sweety Image Art Direction", "type": "project"}
  ],
  "edges": [
    {"source": "project:yu-0312/editorial-vision-studio", "target": "concept:editorial-visual-planning", "relation": "README 将项目描述为从用途和视觉语言开始规划 AI 图像的工作流", "status": "source_claim", "evidence": "https://github.com/Yu-0312/editorial-vision-studio/blob/efd81c23eef663f6b145ef1386a2c3f2ec4065c8/README.md"},
    {"source": "project:yu-0312/editorial-vision-studio", "target": "feature:model-prompt-adapters", "relation": "README 自述通过 adapters 输出适用于 GPT Image、Flux、Ideogram 或通用工具的提示词", "status": "source_claim", "evidence": "https://github.com/Yu-0312/editorial-vision-studio/blob/efd81c23eef663f6b145ef1386a2c3f2ec4065c8/README.md"},
    {"source": "project:yu-0312/editorial-vision-studio", "target": "feature:visual-system-continuity", "relation": "README 自述可锁定风格、色盘、字体和材质层级以延续系列图像", "status": "source_claim", "evidence": "https://github.com/Yu-0312/editorial-vision-studio/blob/efd81c23eef663f6b145ef1386a2c3f2ec4065c8/README.md"},
    {"source": "project:yu-0312/editorial-vision-studio", "target": "license:mit", "relation": "固定版本 LICENSE 标明 MIT License", "status": "verified", "evidence": "https://github.com/Yu-0312/editorial-vision-studio/blob/efd81c23eef663f6b145ef1386a2c3f2ec4065c8/LICENSE"},
    {"source": "project:yu-0312/editorial-vision-studio", "target": "project:threerocks/sweety-image-art-direction", "relation": "分析：前者侧重生成前视觉规划，后者侧重指定修改目标和结果复查，两者可作为图像创作流程中的互补参考", "status": "analysis", "evidence": "https://github.com/Yu-0312/editorial-vision-studio/blob/efd81c23eef663f6b145ef1386a2c3f2ec4065c8/README.md ; https://github.com/threerocks/sweety-image-art-direction/blob/07cddd3689510be976f9a48bdeac5ae029752fd7/README.md"}
  ]
}
```
