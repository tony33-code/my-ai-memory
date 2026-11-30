---
record_kind: topic_summary
reader_include: true
checked: 2026-11-30
summary: >-
  对照照片/空间重建、Blender Agent 流程、生成式 3D 插件、参数化 CAD 和 OpenUSD BRep 几何库，按可编辑性与工程约束选型。
related_cards:
  - tools/3d-model-anything.md
  - tools/anymachine.md
  - tools/blender-skills.md
  - tools/camera-to-blender.md
  - tools/scenario-blender-plugin.md
  - tools/solidcraft.md
  - tools/soma-cad.md
  - tools/usd-brep.md
---

# 三维建模、CAD 与 Agent 工作流

3D 资料跨越“从影像得到场景”“用脚本或 Agent 编辑 Blender”“构建参数化几何”和“在 OpenUSD 中承载精确曲面”。若最终目标是制造，优先选择尺寸、约束和可编辑特征明确的 CAD 流程；生成网格和视觉重建适合做起点，不自动具备可制造性。

| 输入与目标 | 资料 | 核对重点 |
| --- | --- | --- |
| LiDAR、照片到可编辑场景 | [3D Model Anything](../tools/3d-model-anything.md) | 对照尺寸、房间几何和后续修改成本 |
| 单物体照片到 Blender 模型 | [Camera to Blender](../tools/camera-to-blender.md) | 流程依赖外部 Tripo3D 服务并需检查拓扑 |
| 以 Agent/脚本创作 Blender 资产 | [AnyMachine](../tools/anymachine.md)、[Blender Skills](../tools/blender-skills.md) | 仓库实验示例与本机可复现能力分开判断 |
| 在 Blender 场景内生成资产 | [Scenario Blender Plugin](../tools/scenario-blender-plugin.md) | 依赖在线账户、密钥与额度 |
| 参数化零件和装配 | [SolidCraft](../tools/solidcraft.md)、[SOMA](../tools/soma-cad.md) | 检查尺寸约束、特征历史、装配和导出能力 |
| OpenUSD 精确曲面几何 | [USD BRep](../tools/usd-brep.md) | 这是工程库，不是开箱即用的 CAD 桌面应用 |

建议按交付目标评估：可视化场景看几何完整度与材质，打印零件看尺寸、壁厚、闭合实体和导出格式，Agent 建模则额外检查命令可回放性和版本历史。模型预览通过不代表打印或装配通过。

**证据范围**　2026-11-30 核对上述八张正式卡片及项目文档。项目阶段、服务依赖和本机运行状态以各卡片记录为准；未进行统一建模或打印验收。
