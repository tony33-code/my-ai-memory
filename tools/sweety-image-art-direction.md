---
type: github
status: processed
created: 2026-10-10
record_kind: knowledge_card
card_id: sweety-image-art-direction
subcategory: "视觉设计与图片生成"
graph_include: true
summary: "sweety-image-art-direction 是手动调用的图像美术指导 Skill，可把视觉问题转成修改目标和提示词，并检查指定元素是否保留。生图依赖宿主工具，效果未验证。"
key_points:
- "不自动触发，也不需 API key 或额外包；没有图像生成宿主时只提供美术方案和提示词。"
- "示例不是实测结果，项目也不保证每次修改都会改善图像。"
- "许可为 MIT。"
repositories:
  - https://github.com/threerocks/sweety-image-art-direction
archive_manifests:
  - storage/repositories/threerocks/sweety-image-art-direction/versions/07cddd3689510be976f9a48bdeac5ae029752fd7/manifest.json
discovery_urls:
  - https://github.com/threerocks/sweety-image-art-direction
---

# Sweety Image Art Direction：图像美术指导 Skill

## 项目要点

Sweety Image Art Direction 是帮助图像生成工具理解美术意图的 Skill，重点是从参考图中拆分人物、服装、构图和画风，再围绕用户本轮目标提出有边界的修改。输入是参考图和希望改变的部分，使用时明确哪些元素要保留、哪些要调整，并检查非目标内容是否被改动。

该 Skill 可辅助人像、现实场景、商品、海报、信息图和手绘图的创作或修改。流程会区分参考图提供的人物、服装、构图和画风信息，并围绕本轮目标修改、复查非目标变化。

## 判断

它提供了一套可复用的图像修改约束和检查指令，适合作为宿主图像模型前的规划与迭代辅助。质量效果取决于宿主模型与人工判断；Skill 本身不生成或验证图像事实。

## 限制

- 未安装 Skill，也未使用图像生成/编辑工具验证效果。
- 提示词遵循情况、身份/构图保留能力和不同宿主的兼容性未实测。

## 相关项目

- 可与图像生成和编辑工具配合，作为美术方案拆分、参考图职责标注和修改结果复查的辅助流程。

## 来源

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
