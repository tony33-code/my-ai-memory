---
type: github
status: processed
created: 2026-10-24
record_kind: knowledge_card
card_id: 3d-model-anything
subcategory: 开发与设计参考
graph_include: true
summary: "把 iPhone/iPad 空间扫描和照片测量结合 AI 编码代理，迭代重建可编辑的 Three.js 室内场景。"
key_points:
- "这是需要多轮检查和修整的扫描建模流程，不是一键生成完美模型。"
- "项目包含 iOS 采集应用、Three.js 查看器、scan-to-threejs Agent skill 和办公室示例。"
- "现场采集需要带 LiDAR、运行 iOS 17 或更高版本的设备；本机及 App Store 可用性未验证。"
repositories:
- https://github.com/wesbos/3d-model-anything
archive_manifests:
- storage/repositories/wesbos/3d-model-anything/versions/31b2dc9da3fb541e501f2f0936e55b32afb70ee8/manifest.json
discovery_urls:
- https://github.com/wesbos/3d-model-anything
---

# 3D Model Anything：空间扫描到可编辑场景

## 项目要点

3D Model Anything 是从房间扫描和照片资料重建可编辑 Three.js 场景的项目，目标是把现场空间变成可浏览、可继续修改的模型。输入包括 iPhone/iPad LiDAR 扫描、照片和尺寸信息，Agent Skill 引导多轮检查、修整和对照渲染；它不是拍一张照片就生成完美 CAD 的一键工具。

查看器提供娃娃屋、漫游、俯视和线框等视图；Agent skill 指导检查测量与照片、创建模型并对比渲染结果。

项目公布的查看器开发方式为 Node.js 22.12 及以上版本、npm ci 和 npm run dev。它说明原始扫描和照片集合没有随办公室示例分发，Scan 与 Overlay 模式在示例中关闭。

采集应用记录 RoomPlan 结构、LiDAR 网格、带姿态的照片和深度帧；现场扫描需 LiDAR 设备和 iOS 17 及以上。没有 LiDAR 时仍可导入并查看扫描。仓库提供的是应用源码，App Store 发布是单独步骤，不能据此认定商店版本已可下载。

## 核实结果

- 核心流程是采集证据、使用 Agent 进行测量和建模、再比较相机视角；不是自动完成的扫描转换。
- 项目称可复用源码和 skill 使用 MIT 许可，并说明办公室示例图片/纹理有单独条款；使用素材前仍需分别核对对应条款。

## 判断

它适合研究“空间采集数据 + Agent 编码 + 可视化比较”的人机协作建模流程。扫描质量、坐标对齐、照片覆盖和模型修改仍需要人工检查；README 也把工作流范围限定在房间和室内环境。

## 限制

- 未在本机编译 iOS 应用、启动查看器或验证 skill。
- 未用 LiDAR 设备实测扫描精度、照片覆盖和空间坐标对齐。
- App Store 发布状态未核实；办公室示例不包含原始扫描包和照片集。

## 相关项目

- 与 tools/solidcraft.md 的 CAD 建模主题相关；本项目重点是扫描驱动的室内场景重建。

## 来源

- Repository: https://github.com/wesbos/3d-model-anything
- Discovery URL: https://github.com/wesbos/3d-model-anything
- Capture record: tools/2026-10-24-130203.md
- Archived code: storage/repositories/wesbos/3d-model-anything/mirror.git
- Captured commit: 31b2dc9da3fb541e501f2f0936e55b32afb70ee8
- README: https://github.com/wesbos/3d-model-anything/blob/31b2dc9da3fb541e501f2f0936e55b32afb70ee8/README.md
- Checked: 2026-10-28; manifest 标记 complete，无警告、子模块
- Access: 固定 commit、根 README 和采集应用 README 已归档；未运行项目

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
