---
type: github
status: processed
created: 2026-10-10
record_kind: knowledge_card
card_id: editorial-vision-studio
subcategory: "视觉设计与图片生成"
graph_include: true
summary: >-
  Editorial Vision Studio 是 README 自述的 AI 图像视觉规划工作流：从用途和视觉语言规划版面、风格、提示词与产后复查，并支持视觉系统延续。固定 commit 源码归档完整，MIT 许可，保留 24 个提交；尚未安装或实测生成效果。
key_points:
  - "README 自述工作流覆盖用途判断、视觉方向、版面与提示词生成，以及生成后评分和最多三轮修正。"
  - "README 提供 GPT Image、Flux、Ideogram 等模型提示词适配器；图像生成由外部宿主工具完成。"
  - "固定 commit 的 LICENSE 为 MIT；源码镜像为 2,008,562 字节，保留完整 24 个提交。"
  - "归档 manifest 标记 complete，无警告、无子模块；本机未安装 Skill 或验证生图质量。"
repositories:
  - https://github.com/Yu-0312/editorial-vision-studio
archive_manifests:
  - storage/repositories/yu-0312/editorial-vision-studio/versions/efd81c23eef663f6b145ef1386a2c3f2ec4065c8/manifest.json
discovery_urls:
  - https://github.com/Yu-0312/editorial-vision-studio
---

# Editorial Vision Studio：AI 图像视觉规划 Skill

## Overview

固定 commit 的 README 将 Editorial Vision Studio 描述为 AI 图像生成和编辑设计的视觉规划工作流。它从用途与视觉语言出发，规划版面、字体、色盘、抽象程度和材质，再编译成图像模型可用的提示词。README 还自述支持生成前检查、生成后评分与有限轮次修正，并可锁定一套视觉系统以延续多张图的风格。

## Category

软件与开发工具 / 视觉设计与图片生成

## Source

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

## Repository Description

README 自述该工作流可将主题、照片、品牌想法或粗略参考整理为视觉方向，包括用途、视觉语言、版面、风格、修正策略和模型提示词。它列出 ivory postcard、vintage travel poster 和 papercraft diorama 等 presets；README 强调这些示例是不同 preset，不应视为系统默认值。

README 描述的流程包括先选择或提议视觉方向，再规划构图和文字、通过 adapters 输出 GPT Image、Flux、Ideogram 或通用模型提示词，检查生成前的冲突，并在生成后评估多个维度、只修正问题最明显的一层，最多迭代三轮。README 还自述可锁定色盘、字体和材质层级，用于扩展成多张图片或成套输出。

README 给出的 Codex Skill 安装示例是将仓库复制或链接到 `~/.codex/skills/editorial-vision-studio`，并通过提示词显式调用。仓库本身不替代图像生成模型。

## Verified Facts

- 固定归档 commit 为 `efd81c23eef663f6b145ef1386a2c3f2ec4065c8`；Git 镜像为 2,008,562 字节，共 24 个提交。低于 100,000,000 字节阈值，因此保留历史。
- 归档 manifest 标记 `complete: true`，`warnings` 和 `submodules` 为空。固定 commit 的 LICENSE 为 MIT。
- README 介绍的功能、presets、适配器和安装步骤属于仓库自述；没有在本机安装或执行验证。

## Analysis

它把图像生成前的视觉决策拆成可复用的规划步骤，适合作为模型提示词准备和系列图片视觉一致性的参考。成图质量、提示词适配效果和跨模型兼容性仍需用实际宿主工具验证。

## Unknowns and Limits

- 未安装 Skill，也未验证 Codex 中的调用体验。
- 未使用 GPT Image、Flux、Ideogram 或其他模型测试提示词适配和成图质量。
- 仓库之外的模型能力、可用性和费用不在源码归档范围内。

## Relation To My Research

- 可与 [Sweety Image Art Direction](tools/sweety-image-art-direction.md) 配合参考：本项目侧重生成前的视觉方向与结构化提示词，Sweety 卡片侧重明确编辑目标及生成结果复查。此为基于两份项目 README 的分析。

## Research Value and Risks

参考价值中等：工作流拆解细致，包含模型适配、生成前检查和生成后迭代；主要风险是 README 的能力描述尚未在本机验证，实际效果取决于宿主模型。

## Next Action

- [ ] 安装到隔离的 Codex Skill 目录，使用一张测试图核对视觉规划、模型提示词和生成结果之间的差异。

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
