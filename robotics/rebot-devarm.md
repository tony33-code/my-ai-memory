---
type: github
status: processed
created: 2026-10-27
record_kind: knowledge_card
card_id: rebot-devarm
subcategory: ''
graph_include: true
summary: reBot-DevArm 是 Seeed 提供的 B601-DM 与 B601-RS 开源机械臂项目，归档 commit 包含硬件图纸、BOM、SDK
  与多种机器人软件生态资料。README 列出的硬件和软件能力未在本机实测。
key_points:
- 仓库包含 B601-DM 与 B601-RS 两种机械臂的软硬件资料。
- README 自述覆盖 Python SDK、ROS、Isaac Sim、LeRobot 等集成。
- 固定 commit 代码树归档完整；仓库超过 100 MB，未保留 Git 历史。
repositories:
- https://github.com/Seeed-Projects/reBot-DevArm
- https://github.com/seeed-projects/rebot-devarm
archive_manifests:
- storage/repositories/seeed-projects/rebot-devarm/versions/13bebbfb704d0a3863f142b8390d3ad1de61f180/manifest.json
discovery_urls:
- https://github.com/Seeed-Projects/reBot-DevArm
---

# reBot-DevArm 开源机械臂

## Overview

reBot-DevArm 仓库记录 Seeed reBot Arm B601-DM 与 B601-RS 两款机械臂的硬件和软件资料，项目将实体机械臂、零件文件、BOM 与机器人开发生态整合在同一仓库中。

## Category

机器人与具身智能硬件。

## Source

- Repository: https://github.com/Seeed-Projects/reBot-DevArm
- Capture record: robotics/2026-10-27-103104.md
- Checked: 2026-10-28
- Access: 固定 commit 的中文 README 和代码快照已读取与归档
- Archived code: storage/repositories/seeed-projects/rebot-devarm/mirror.git
- Captured commit: 13bebbfb704d0a3863f142b8390d3ad1de61f180
- README: https://github.com/Seeed-Projects/reBot-DevArm/blob/13bebbfb704d0a3863f142b8390d3ad1de61f180/README_zh.md
- Archive manifest: storage/repositories/seeed-projects/rebot-devarm/versions/13bebbfb704d0a3863f142b8390d3ad1de61f180/manifest.json
- Archive mode: 单 commit 浅快照；Git 历史未下载

## Repository Description

归档 commit 的中文 README 将产品分为 B601-DM（达妙）和 B601-RS（灵足）两个版本，并列出板金/3D 打印件源文件、BOM、Python SDK，以及 ROS1/ROS2、Isaac Sim、LeRobot 等相关资料。README 还链接在线 MuJoCo 数字孪生演示和教程。上述功能、兼容性与适配状态均为项目自述，本卡没有实机或仿真验证。

## Verified Facts

下表数字来自固定 commit README 的硬件参数表，是仓库公布值，不代表本机测量或独立测试。

| 参数 | B601-DM | B601-RS |
| --- | ---: | ---: |
| 额定工作负载 | 1.5 kg | 2.5 kg |
| 最大臂展 | 767 mm | 754 mm |
| 机械臂重量 | 约 4.5 kg | 约 6.7 kg |
| 重复定位精度 | < ±0.2 mm | < ±0.1 mm |
| 自由度 | 6 DOF + 1 夹爪 | 6 DOF + 1 夹爪 |
| 供电电压 | 24 V DC | 48 V DC |

README 的许可标记注明硬件 CERN-OHL-W-2.0、软件 Apache-2.0；此处仅转述 README 标示，部署或采购前仍应查看归档 commit 中的许可文件及相关外部组件许可。

## Analysis

- 判断：该仓库适合作为了解一套开源桌面机械臂的资料入口，尤其是需要同时查硬件文件、物料清单和软件生态时。
- 判断：仓库中列出的软件适配范围较广，但 README 进度表和演示链接不等同于指定硬件版本、固件及环境下的可复现实测。

## Relation To My Research

- 与机器人学习、ROS2 控制、Isaac Sim 和 LeRobot 数据采集相关；本次仅建立项目归档，尚未和本地相关环境联调。

## Unknowns and Limits

- 未购买或组装机械臂，未运行 SDK、ROS、Isaac Sim、LeRobot 或 MuJoCo 演示。
- 硬件参数、适配进度、在线演示状态和价格供货信息均未独立核验。
- GitHub 项目采用固定 commit 快照，不含完整 Git 历史；是否另含外部固件、模型权重或第三方依赖需以各子目录说明为准。

## Next Action

- [ ] 若用于采购或实验，先核对归档 commit 对应的机械图纸、BOM、电机版本与许可文件，并与供应商确认套件差异。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "repo:seeed-projects/rebot-devarm", "label": "reBot-DevArm", "type": "project"},
    {"id": "robot:rebot-arm-b601-dm", "label": "reBot Arm B601-DM", "type": "robot"},
    {"id": "robot:rebot-arm-b601-rs", "label": "reBot Arm B601-RS", "type": "robot"},
    {"id": "software:ros2", "label": "ROS2", "type": "software"},
    {"id": "framework:lerobot", "label": "LeRobot", "type": "framework"},
    {"id": "simulator:isaac-sim", "label": "Isaac Sim", "type": "simulator"}
  ],
  "edges": [
    {"source": "repo:seeed-projects/rebot-devarm", "target": "robot:rebot-arm-b601-dm", "relation": "README 列出该机械臂型号", "status": "source_claim", "evidence": "https://github.com/Seeed-Projects/reBot-DevArm/blob/13bebbfb704d0a3863f142b8390d3ad1de61f180/README_zh.md"},
    {"source": "repo:seeed-projects/rebot-devarm", "target": "robot:rebot-arm-b601-rs", "relation": "README 列出该机械臂型号", "status": "source_claim", "evidence": "https://github.com/Seeed-Projects/reBot-DevArm/blob/13bebbfb704d0a3863f142b8390d3ad1de61f180/README_zh.md"},
    {"source": "repo:seeed-projects/rebot-devarm", "target": "software:ros2", "relation": "README 描述 ROS2 控制器集成", "status": "source_claim", "evidence": "https://github.com/Seeed-Projects/reBot-DevArm/blob/13bebbfb704d0a3863f142b8390d3ad1de61f180/README_zh.md"},
    {"source": "repo:seeed-projects/rebot-devarm", "target": "framework:lerobot", "relation": "README 描述 LeRobot 适配", "status": "source_claim", "evidence": "https://github.com/Seeed-Projects/reBot-DevArm/blob/13bebbfb704d0a3863f142b8390d3ad1de61f180/README_zh.md"},
    {"source": "repo:seeed-projects/rebot-devarm", "target": "simulator:isaac-sim", "relation": "README 描述 Isaac Sim 仿真集成", "status": "source_claim", "evidence": "https://github.com/Seeed-Projects/reBot-DevArm/blob/13bebbfb704d0a3863f142b8390d3ad1de61f180/README_zh.md"}
  ]
}
```
