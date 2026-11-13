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

## 内容

这是一套用于把单张照片延展成“双世界”竖版海报的图像提示词，不是独立应用。提示词要求上半保留原照片，下半创作与之相接的第二场景；连接处沿用照片里已有的道路、水线、枝条、建筑或光线，再用象牙白纸感、拼贴碎片和少量手绘线条构成新画面。它的核心作用是让两部分围绕同一视觉锚点衔接，而不是把两张图简单拼在一起。

使用时提供一张照片，指出要保留的主体和可延伸的结构，再按提示词约束生成 3:4 海报；结果会受具体模型和输入图影响。

## 核实结果

- 归档正文包含完整的附带文章文本，媒体清单有 8 张图片。证据：[原帖](https://x.com/sukiea1008/status/2107363309846675598?s=46)。
- 原文要求避免拼接多张照片，并要求上半部分尽量保留人物姿势、空间关系、色调和自然光；这是提示词内容，不代表图像模型一定遵从。

## 判断

提示词的核心约束是“上下两半由同一个可见结构连接”，把常见的双图拼贴改成由原照片自然延展的场景。可迁移的写法包括：先定义不可更改区域，再明确过渡锚点、下半部分材质和禁止项。具体输出质量依赖模型、输入照片和提示词执行情况。

## 限制

- 原作者使用的生成模型、生成设置和完整输入图未明确核实。
- 没有本地复现提示词或比较不同模型输出。

## 相关项目

- 通用图像生成提示词；未发现明确 GitHub 项目。

## 备注

原始英文提示词保存在 storage/posts/x-2107363309846675598/013de0b4e33ce44d/content.md。

## 来源

- X: https://x.com/sukiea1008/status/2107363309846675598?s=46
- Author: @SukieA1008
- Capture record: tools/2026-10-07-205300-x-sukiea1008-46675598.md
- Checked: 2026-10-16
- Access: 原帖、附带 X 文章全文和 8 张图已保存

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
