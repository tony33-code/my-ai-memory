---
type: github
status: processed
created: 2026-10-27
record_kind: knowledge_card
card_id: rebot-devarm
subcategory: ''
graph_include: true
summary: "reBot-DevArm 收录 Seeed B601-DM 与 B601-RS 两种机械臂的图纸、BOM、SDK，以及 ROS、Isaac Sim、LeRobot 等资料；硬件参数和适配状态未实测。"
key_points:
- "B601-DM 对应达妙版本，B601-RS 对应灵足版本；选型时需核对各自图纸和部件清单。"
- "仓库提供 Python SDK、ROS、Isaac Sim 和 LeRobot 相关资料，文档不代表实机兼容性已验证。"
repositories:
- https://github.com/Seeed-Projects/reBot-DevArm
- https://github.com/seeed-projects/rebot-devarm
archive_manifests:
- storage/repositories/seeed-projects/rebot-devarm/versions/13bebbfb704d0a3863f142b8390d3ad1de61f180/manifest.json
discovery_urls:
- https://github.com/Seeed-Projects/reBot-DevArm
---

# reBot-DevArm 开源机械臂

## 项目要点

reBot-DevArm 是一套开源机械臂设计与软件资料，目的是让使用者能按不同电机版本获取结构文件、驱动接口和机器人软件示例。先选 B601-DM 或 B601-RS，再查对应 BOM、加工文件和 SDK/ROS/仿真资料；下面列出各部分与尚未验证的兼容性。

仓库分为 B601-DM（达妙）和 B601-RS（灵足）两个版本，提供板金/3D 打印源文件、BOM、Python SDK、ROS1/ROS2、Isaac Sim 与 LeRobot 资料，也链接 MuJoCo 数字孪生演示。硬件参数、兼容性和适配状态均未实机或仿真验证。

## 核实结果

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

## 判断

- 判断：该仓库适合作为了解一套开源桌面机械臂的资料入口，尤其是需要同时查硬件文件、物料清单和软件生态时。
- 判断：仓库中列出的软件适配范围较广，但 README 进度表和演示链接不等同于指定硬件版本、固件及环境下的可复现实测。

## 限制

- 未购买或组装机械臂，未运行 SDK、ROS、Isaac Sim、LeRobot 或 MuJoCo 演示。
- 硬件参数、适配进度、在线演示状态和价格供货信息均未独立核验。


## 相关项目

- 与机器人学习、ROS2 控制、Isaac Sim 和 LeRobot 数据采集相关；本次仅建立项目归档，尚未和本地相关环境联调。

## 来源

- Repository: https://github.com/Seeed-Projects/reBot-DevArm
- Capture record: robotics/2026-10-27-103104.md
- Checked: 2026-10-28
- Access: 固定 commit 的中文 README 和代码快照已读取与归档
- Archived code: storage/repositories/seeed-projects/rebot-devarm/mirror.git
- Captured commit: 13bebbfb704d0a3863f142b8390d3ad1de61f180
- README: https://github.com/Seeed-Projects/reBot-DevArm/blob/13bebbfb704d0a3863f142b8390d3ad1de61f180/README_zh.md
- Archive manifest: storage/repositories/seeed-projects/rebot-devarm/versions/13bebbfb704d0a3863f142b8390d3ad1de61f180/manifest.json
- Archive mode: 单 commit 浅快照；Git 历史未下载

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
