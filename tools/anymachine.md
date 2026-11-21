---
type: github
status: processed
created: 2026-11-22
record_kind: knowledge_card
card_id: anymachine
subcategory: AI 游戏与互动创作
graph_include: true
summary: 用 Agent 和 Blender Python 脚本把参考图或生成网格制成可动模型与游戏道具，并逐项检查导出结果的实验仓库。
key_points:
- 机器流程先补足多视图与机构近景，再脚本化构建几何、骨骼和动画。
- 仓库记录参数扫掠、碰撞/穿插检查与 GLB/FBX 回导；实验结果有通过，也有失败或尚未进游戏验证的部分。
- 固定版本展示六组实验且没有服务端点；新项目使用 Blender 5.2，较早实验基于 5.0。
repositories:
- https://github.com/apekshik/anymachine
archive_manifests:
- storage/repositories/apekshik/anymachine/versions/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/manifest.json
discovery_urls:
- https://github.com/apekshik/anymachine
---

# AnyMachine：Blender Agent 三维资产实验

## 项目要点

仓库按输入分为三类：从参考图搭建复杂机器；按部件制作复杂静态道具；以生成网格作为日常物体的外皮，再重建可动关节。每类都以脚本和已有实验为核心，README 将整个仓库定位为实验集合，并注明目前没有服务端点。[固定版本 README](https://github.com/apekshik/anymachine/blob/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/README.md)

参考图流程先生成概念图、六面转面图和机构近景，再写部件/骨骼拆解，之后由 Blender Python 脚本创建几何、材质、UV、绑定和动画。项目用同角度对照渲染检查外观，跨动作检查部件穿插，并把 GLB/FBX 导回空场景核对内容。[PIPELINE.md](https://github.com/apekshik/anymachine/blob/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/PIPELINE.md)

README 报告，Stilt 示例高 30 米、包含 160 个部件、104 根骨骼和 3 段动画；仓库的检查结果记录三段动作均未发现部件交叉。复杂静态道具采用逐部件建模、对照后补细节并烘焙纹理；仓库报告这些模型仍比参考图简单，直升机也尚未在游戏中验证。[Stilt 实验记录](https://github.com/apekshik/anymachine/blob/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/stilt/NOTES.md) [固定版本 README](https://github.com/apekshik/anymachine/blob/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/README.md)

生成网格路线会测量关节轴并重建活动零件，控制量以 0–1 参数导出为线性 glTF 动画，再扫参检查碰撞、参数限幅和步态滑动。README 汇总的背包实验中，卷口包通过检查，普通背包和拉链背包仍在控制互相作用时出现失败。[固定版本 README](https://github.com/apekshik/anymachine/blob/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/README.md) [背包实验记录](https://github.com/apekshik/anymachine/blob/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/backpacks/NOTES.md)

## 使用条件与限制

- 参考图阶段保留人工选择设计和审核参考图的步骤；仓库展示的是构建流程及实验资产，不是即用型生成服务。[PIPELINE.md](https://github.com/apekshik/anymachine/blob/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/PIPELINE.md)
- 主要示例使用 Blender 5.2，较早实验使用 Blender 5.0。重新生成参考图和动作视频需要 FAL_KEY；建模、渲染和验证脚本可离线运行。[PIPELINE.md](https://github.com/apekshik/anymachine/blob/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/PIPELINE.md) [固定版本 README](https://github.com/apekshik/anymachine/blob/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/README.md)
- 固定版本附 MIT License；README 和流程文档没有单独说明仓库内生成图像、视频素材的使用授权。[LICENSE](https://github.com/apekshik/anymachine/blob/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/LICENSE)
- 本机未运行 Blender 构建或验证脚本；上文测试结论来自仓库在该固定版本中的实验记录。

## 相关项目

- [Blender Skills](tools/blender-skills.md)：同属 Blender Agent 工作流；AnyMachine 提供脚本建模与验证实验，Blender Skills 提供操作技能和参考资料。

## 来源

- Repository: https://github.com/apekshik/anymachine
- Discovery URL: https://github.com/apekshik/anymachine
- Capture record: tools/2026-11-21-194141.md
- Archived code: storage/repositories/apekshik/anymachine/
- Commit: d5e8889eef0b33e0bbe62ddca6f713f94b154b68
- README: https://github.com/apekshik/anymachine/blob/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/README.md
- Pipeline: https://github.com/apekshik/anymachine/blob/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/PIPELINE.md
- License: https://github.com/apekshik/anymachine/blob/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/LICENSE
- Checked: 2026-11-22
- Archive: complete, 579 paths, one-commit shallow snapshot; no submodules or LFS objects. Full Git history was removed because the mirror exceeded 100 MB.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:apekshik/anymachine", "label": "AnyMachine", "type": "project"},
    {"id": "workflow:reference-first-blender-modeling", "label": "参考图驱动的 Blender 建模", "type": "workflow"},
    {"id": "software:blender", "label": "Blender", "type": "software"},
    {"id": "format:glb", "label": "GLB", "type": "format"},
    {"id": "format:fbx", "label": "FBX", "type": "format"}
  ],
  "edges": [
    {"source": "project:apekshik/anymachine", "target": "workflow:reference-first-blender-modeling", "relation": "PIPELINE 描述了先生成多视图参考再脚本构建和检查模型的流程", "status": "source_claim", "evidence": "https://github.com/apekshik/anymachine/blob/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/PIPELINE.md"},
    {"source": "project:apekshik/anymachine", "target": "software:blender", "relation": "项目使用 Blender Python 脚本建模、渲染和导出", "status": "source_claim", "evidence": "https://github.com/apekshik/anymachine/blob/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/README.md"},
    {"source": "project:apekshik/anymachine", "target": "format:glb", "relation": "项目将可动模型导出为 GLB 并回导核验", "status": "source_claim", "evidence": "https://github.com/apekshik/anymachine/blob/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/PIPELINE.md"},
    {"source": "project:apekshik/anymachine", "target": "format:fbx", "relation": "Stilt 示例导出并核验 FBX", "status": "source_claim", "evidence": "https://github.com/apekshik/anymachine/blob/d5e8889eef0b33e0bbe62ddca6f713f94b154b68/stilt/NOTES.md"}
  ]
}
```
