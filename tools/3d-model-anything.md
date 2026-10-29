---
type: github
status: processed
created: 2026-10-24
record_kind: knowledge_card
card_id: 3d-model-anything
subcategory: 开发与设计参考
graph_include: true
summary: 把 iPhone/iPad 空间扫描、照片测量与 AI 编码代理结合，迭代重建可编辑的 Three.js 室内场景。
key_points:
- README 将其定位为室内扫描到 Three.js 建模的迭代工作流，不是一键完美建模。
- 项目包含 iOS 采集应用、Three.js 查看器、scan-to-threejs Agent skill 和办公室示例。
- 现场扫描需要装有 LiDAR、运行 iOS 17 及以上版本的设备；未验证本机或 App Store 可用性。
repositories:
- https://github.com/wesbos/3d-model-anything
archive_manifests:
- storage/repositories/wesbos/3d-model-anything/versions/31b2dc9da3fb541e501f2f0936e55b32afb70ee8/manifest.json
discovery_urls:
- https://github.com/wesbos/3d-model-anything
---

# 3D Model Anything：空间扫描到可编辑场景

## Overview

README 描述了一个以房间和室内环境为主的重建工作流：用 iPhone/iPad 采集几何和照片，再通过 Agent skill 将测量与照片逐步重建为可编辑 Three.js 场景。README 明确称其是迭代重建流程，不是“一键扫描到完美模型”的转换器。

## Category

通用软件 / 3D 建模与开发工具

## Source

- Repository: https://github.com/wesbos/3d-model-anything
- Discovery URL: https://github.com/wesbos/3d-model-anything
- Capture record: tools/2026-10-24-130203.md
- Archived code: storage/repositories/wesbos/3d-model-anything/mirror.git
- Captured commit: 31b2dc9da3fb541e501f2f0936e55b32afb70ee8
- README: https://github.com/wesbos/3d-model-anything/blob/31b2dc9da3fb541e501f2f0936e55b32afb70ee8/README.md
- Checked: 2026-10-28; manifest 标记 complete，无警告、子模块
- Access: 固定 commit、根 README 和采集应用 README 已归档；未运行项目

## Repository Description

根 README 自述仓库包含 iPhone 采集应用、Three.js 查看器、scan-to-threejs Agent skill 和办公室演示。查看器提供娃娃屋、漫游、俯视、线框等视图；skill 指导 Agent 检查测量与照片、创建模型并比较渲染视图。

README 给出的查看器开发方式为 Node.js 22.12 及以上版本、npm ci 和 npm run dev。它说明原始扫描和照片集合没有随办公室示例分发，Scan 与 Overlay 模式在示例中关闭。

采集应用 README 自述其记录 RoomPlan 结构、LiDAR 网格、带姿态的照片和深度帧；现场扫描要求 LiDAR 设备和 iOS 17 及以上。根 README 说明无 LiDAR 设备仍可导入和查看扫描。仓库提供的是应用源码，App Store 发布是单独步骤，不能据此认定商店版本已可下载。

## Verified Facts

- 固定版本为 31b2dc9da3fb541e501f2f0936e55b32afb70ee8；归档包含仓库树及两个 README，manifest 没有报告子模块或其他警告。
- README 将核心流程描述为采集证据、使用 Agent 进行测量和建模、再比较相机视角；不是自动完成的扫描转换。
- README 称可复用源码和 skill 使用 MIT 许可，并说明办公室示例图片/纹理有单独条款；使用素材前仍需分别核对对应条款。

## Analysis

它适合研究“空间采集数据 + Agent 编码 + 可视化比较”的人机协作建模流程。扫描质量、坐标对齐、照片覆盖和模型修改仍需要人工检查；README 也把工作流范围限定在房间和室内环境。

## Unknowns and Limits

- 未在本机编译 iOS 应用、启动查看器或验证 skill。
- 未用 LiDAR 设备实测采集流程；README 中的设备要求属于项目文档说明。
- App Store 发布状态未核实；办公室示例不包含原始扫描包和照片集。

## Relation To My Research

- 与 tools/solidcraft.md 的 CAD 建模主题相关；本项目重点是扫描驱动的室内场景重建。

## Research Value and Risks

中等参考价值：可用于比较扫描数据、Agent 建模和 Three.js 展示的组合方式。采集内容可能包含住宅布局和个人物品，发布自有扫描前需检查隐私和素材许可。

## Next Action

- [ ] 如需评估，先在隔离的 Node.js 环境启动示例查看器，再用 LiDAR 设备按 README 采集一个非敏感房间。

## Knowledge Graph

~~~knowledge-graph
{
  "nodes": [
    {"id": "project:wesbos/3d-model-anything", "label": "3D Model Anything", "type": "project"},
    {"id": "workflow:scan-to-threejs", "label": "扫描到 Three.js 场景重建", "type": "workflow"},
    {"id": "tool:threejs", "label": "Three.js", "type": "software"},
    {"id": "tool:scan-to-threejs-skill", "label": "scan-to-threejs Agent skill", "type": "agent_skill"}
  ],
  "edges": [
    {"source": "project:wesbos/3d-model-anything", "target": "workflow:scan-to-threejs", "relation": "README 描述的主要工作流", "status": "source_claim", "evidence": "https://github.com/wesbos/3d-model-anything/blob/31b2dc9da3fb541e501f2f0936e55b32afb70ee8/README.md"},
    {"source": "project:wesbos/3d-model-anything", "target": "tool:threejs", "relation": "README 描述查看器使用 Three.js", "status": "source_claim", "evidence": "https://github.com/wesbos/3d-model-anything/blob/31b2dc9da3fb541e501f2f0936e55b32afb70ee8/README.md"},
    {"source": "project:wesbos/3d-model-anything", "target": "tool:scan-to-threejs-skill", "relation": "README 提供用于重建流程的 Agent skill", "status": "source_claim", "evidence": "https://github.com/wesbos/3d-model-anything/blob/31b2dc9da3fb541f2f0936e55b32afb70ee8/README.md"}
  ]
}
~~~
