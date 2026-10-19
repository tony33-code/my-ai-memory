---
type: x
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: second-world-poster-prompt
subcategory: "视觉设计与图片生成"
graph_include: true
summary: >-
  这份图像提示词要求以单张照片生成 3:4 海报，上半保留原图，下半延展为由道路、水线等自然结构连接的第二世界，并采用纸张拼贴与少量手绘元素。具体遵循程度取决于图像模型和输入图。
key_points:
  - "上下区域通过原图中可见的结构连续过渡，而非简单拼接两张照片。"
  - "提示词明确保留原图主体与空间关系，并约束下半部分材质和禁止项。"
  - "已归档提示词和图片，不代表不同模型都会稳定遵循。"
archive_manifests:
- storage/posts/x-2107363309846675598/013de0b4e33ce44d/manifest.json
repositories: []
discovery_urls:
- https://x.com/sukiea1008/status/2107363309846675598?s=46
---

# Second World 双世界海报提示词结构

## Source

- X: https://x.com/sukiea1008/status/2107363309846675598?s=46
- Author: @SukieA1008
- Capture record: tools/2026-10-07-205300-x-sukiea1008-46675598.md
- Checked: 2026-10-16
- Access: 原帖、附带 X 文章全文和 8 张图已保存

## Original Post Content

主帖只有“这个提示词很有趣”，实际主体是附带 X 文章中的英文图像提示词。它要求每次只用一张输入照片，生成竖版 3:4 海报：上半保留原照片，下半延展为与照片相连的“第二世界”。提示词强调中心分割线要沿着原图中自然存在的道路、水线、枝条、建筑或光线延续；下半用象牙白纸张、拼贴碎片和少量手绘线条，保留留白，并按每张照片设计不同的交互。

## Verified Details

- 归档正文包含完整的附带文章文本，媒体清单有 8 张图片。证据：[原帖](https://x.com/sukiea1008/status/2107363309846675598?s=46)。
- 原文要求避免拼接多张照片，并要求上半部分尽量保留人物姿势、空间关系、色调和自然光；这是提示词内容，不代表图像模型一定遵从。

## Analysis

提示词的核心约束是“上下两半由同一个可见结构连接”，把常见的双图拼贴改成由原照片自然延展的场景。可迁移的写法包括：先定义不可更改区域，再明确过渡锚点、下半部分材质和禁止项。具体输出质量依赖模型、输入照片和提示词执行情况。

## Unknowns and Limits

- 原作者使用的生成模型、生成设置和完整输入图未明确核实。
- 没有本地复现提示词或比较不同模型输出。

## Related Projects

- 通用图像生成提示词；未发现明确 GitHub 项目。

## My Notes

原始英文提示词保存在 storage/posts/x-2107363309846675598/013de0b4e33ce44d/content.md。

## Value

中高：提示词把构图关系和禁止项写得清楚，适合作为图像提示词结构参考。

## Graph Relations

```knowledge-graph
{
  "nodes": [
    {"id":"prompt:second-world-poster","label":"Second World 双世界海报提示词","type":"prompt"},
    {"id":"concept:photo-continuity","label":"照片到延展场景的连续性","type":"concept"},
    {"id":"concept:visual-prompt-constraints","label":"视觉提示词约束","type":"concept"}
  ],
  "edges": [
    {"source":"prompt:second-world-poster","target":"concept:photo-continuity","relation":"要求上下场景沿原图结构连续","status":"source_claim","evidence":"https://x.com/sukiea1008/status/2107363309846675598?s=46"},
    {"source":"prompt:second-world-poster","target":"concept:visual-prompt-constraints","relation":"定义照片保真、材质、留白和禁止项","status":"source_claim","evidence":"https://x.com/sukiea1008/status/2107363309846675598?s=46"}
  ]
}
```
