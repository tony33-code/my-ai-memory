---
type: github
status: processed
created: 2026-10-10
record_kind: knowledge_card
card_id: sweety-image-art-direction
subcategory: "视觉设计与图片生成"
graph_include: true
summary: >-
  sweety-image-art-direction 是一个需手动调用的图像美术指导 Skill，负责把视觉问题转成修改目标和提示词，并检查结果是否改变指定保留项；图像生成仍由宿主工具完成。固定 commit 的源码完整归档，许可为 MIT；本次未安装或生成图片验证。
key_points:
  - "固定归档 commit 为 07cddd3689510be976f9a48bdeac5ae029752fd7；镜像 46,874 字节，保留 2 个提交。"
  - "README 自述该 Skill 不自动触发、不要求 API key 或额外包；实际生图/编辑依赖宿主工具。"
  - "固定版本 LICENSE 为 MIT；归档清单无警告且无子模块。"
  - "README 明确示例不是已验证生成结果，也不保证每张图都会改善。"
repositories:
  - https://github.com/threerocks/sweety-image-art-direction
archive_manifests:
  - storage/repositories/threerocks/sweety-image-art-direction/versions/07cddd3689510be976f9a48bdeac5ae029752fd7/manifest.json
discovery_urls:
  - https://github.com/threerocks/sweety-image-art-direction
---

# Sweety Image Art Direction：图像美术指导 Skill

## Overview

固定版本 README 将项目描述为需手动调用的图像美术指导 Skill：将“塑料感、光影不自然、画面凌乱”等反馈拆成美术方案、提示词与逐轮检查，同时保留用户指定的人物、构图、配色或画风。实际图像生成和编辑依赖宿主工具提供的能力。

## Category

软件与开发工具 / 视觉设计与图片生成

## Source

- Repository: https://github.com/threerocks/sweety-image-art-direction
- Discovery URL: https://github.com/threerocks/sweety-image-art-direction
- Capture record: `tools/2026-10-10-014900-github-threerocks-sweety-image-art-direction.md`
- Archived code: `storage/repositories/threerocks/sweety-image-art-direction/mirror.git`
- Captured commit: `07cddd3689510be976f9a48bdeac5ae029752fd7`
- README: https://github.com/threerocks/sweety-image-art-direction/blob/07cddd3689510be976f9a48bdeac5ae029752fd7/README.md
- License: https://github.com/threerocks/sweety-image-art-direction/blob/07cddd3689510be976f9a48bdeac5ae029752fd7/LICENSE
- Archive manifest: `storage/repositories/threerocks/sweety-image-art-direction/versions/07cddd3689510be976f9a48bdeac5ae029752fd7/manifest.json`
- Checked: 2026-10-20; manifest reports complete, with no warnings or submodules. Mirror size is 46,874 bytes and history contains 2 commits; history is retained under the 100,000,000-byte threshold.
- Access: fixed-commit README, license and code mirror are available; no installation or image-generation validation was performed.

## Repository Description

README 自述该 Skill 可辅助人像、现实场景、商品、海报、信息图和手绘图的创作或修改。它帮助明确参考图各自提供的人物身份、服装、构图或画风，并建议围绕本轮目标修改后对照原图检查非目标变化。它也可只输出提示词，不生成图片。

README 称该 Skill 不要求 API key、额外脚本、软件包或其他 Skill；安装后仍需显式手动调用。宿主没有图像生成能力时，它只能提供美术方案和提示词；相关服务费用由宿主决定。

## Verified Facts

- 固定 commit 为 `07cddd3689510be976f9a48bdeac5ae029752fd7`。归档 manifest 标记 `complete: true`，`warnings` 与 `submodules` 均为空。
- Git 镜像大小为 46,874 字节，共 2 个提交；低于 100,000,000 字节阈值，因此保留历史。
- 固定版本根目录的 `LICENSE` 为 MIT。
- README 明确说明使用示例不是经过验证的生成结果，且 Skill 不承诺每张图都会改善；模型、输入和编辑能力会影响结果。

## Analysis

它提供了一套可复用的图像修改约束和检查指令，适合作为宿主图像模型前的规划与迭代辅助。质量效果取决于宿主模型与人工判断；Skill 本身不生成或验证图像事实。

## Unknowns and Limits

- 未安装 Skill，也未使用图像生成/编辑工具验证效果。
- 提示词遵循情况、身份/构图保留能力和不同宿主的兼容性未实测。
- README 中的示例属于使用示例，不代表模型实际输出或效果对照结果。

## Relation To My Research

- 可与图像生成和编辑工具配合，作为美术方案拆分、参考图职责标注和修改结果复查的辅助流程。

## Research Value and Risks

参考价值中等。定位和边界较明确，能把笼统视觉反馈转成逐轮修改要求；主要限制是最终表现依赖宿主图像模型，需人工判断是否保留用户要求的元素。

## Next Action

- [ ] 选一张允许编辑的测试图，对照原图记录修改目标、保留项及生成结果的非目标变化。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:threerocks/sweety-image-art-direction", "label": "Sweety Image Art Direction", "type": "project"},
    {"id": "concept:image-art-direction", "label": "图像美术指导", "type": "concept"},
    {"id": "feature:iterative-image-review", "label": "逐轮修改目标与结果检查", "type": "feature"},
    {"id": "dependency:host-image-generation", "label": "宿主图像生成或编辑能力", "type": "dependency"},
    {"id": "license:mit", "label": "MIT License", "type": "license"}
  ],
  "edges": [
    {"source": "project:threerocks/sweety-image-art-direction", "target": "concept:image-art-direction", "relation": "README 将仓库描述为手动调用的图像美术指导 Skill", "status": "source_claim", "evidence": "https://github.com/threerocks/sweety-image-art-direction/blob/07cddd3689510be976f9a48bdeac5ae029752fd7/README.md"},
    {"source": "project:threerocks/sweety-image-art-direction", "target": "feature:iterative-image-review", "relation": "README 自述先明确本轮修改与保留项，再检查结果中的非目标变化", "status": "source_claim", "evidence": "https://github.com/threerocks/sweety-image-art-direction/blob/07cddd3689510be976f9a48bdeac5ae029752fd7/README.md"},
    {"source": "project:threerocks/sweety-image-art-direction", "target": "dependency:host-image-generation", "relation": "README 说明图像生成与编辑使用宿主工具提供的能力", "status": "source_claim", "evidence": "https://github.com/threerocks/sweety-image-art-direction/blob/07cddd3689510be976f9a48bdeac5ae029752fd7/README.md"},
    {"source": "project:threerocks/sweety-image-art-direction", "target": "license:mit", "relation": "固定版本 LICENSE 标明 MIT License", "status": "verified", "evidence": "https://github.com/threerocks/sweety-image-art-direction/blob/07cddd3689510be976f9a48bdeac5ae029752fd7/LICENSE"}
  ]
}
```
