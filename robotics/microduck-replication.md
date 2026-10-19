---
type: github
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: microduck-replication
graph_include: true
summary: >-
  这组资料覆盖 Microduck 官方运行时、强化学习训练、硬件板卡和社区复刻，呈现从仿真策略到 ONNX 再到机器人运行时的多仓库路线。不同硬件方案不能混用，资料也未经过本机或真机验证。
key_points:
  - "官方运行时、训练仓库、HAT 与社区复刻分别承担不同部分。"
  - "Raspberry Pi/OpenRB 和 Radxa/HAT 方案的主控、舵机及总线不同，应按单一版本执行。"
  - "CAD Release 附件未完整归档；保存代码不等于可直接打印或复现。"
repositories:
- https://github.com/AI-FanGe/Microduck-build-tutorial
- https://github.com/Vottivott/microduck-playground
- https://github.com/ai-fange/microduck-build-tutorial
- https://github.com/fanhao375/microduck-replica
- https://github.com/fanhao375/microduck-replica-cad
- https://github.com/pollen-robotics/elec_RPI_Robot_HAT
- https://github.com/pollen-robotics/elec_rpi_robot_hat
- https://github.com/pollen-robotics/microduck
- https://github.com/pollen-robotics/microduck_rl
- https://github.com/vottivott/microduck-playground
archive_manifests:
- storage/repositories/pollen-robotics/microduck/versions/d7560ef059c73fab4177eb247c1774013f6feb9d/manifest.json
- storage/repositories/pollen-robotics/microduck_rl/versions/b02fdea4902c2b93b7d34a83a6f05da4ececb7d3/manifest.json
- storage/repositories/pollen-robotics/elec_rpi_robot_hat/versions/4478fdfb0d6c6766110776bfed44316884e94e52/manifest.json
- storage/repositories/fanhao375/microduck-replica/versions/60c7a87ade422d713ed5cb282338e5a0007a82e2/manifest.json
- storage/repositories/fanhao375/microduck-replica-cad/versions/1214bc668cc5bff4b33cd2b35729cfa6e3ee7583/manifest.json
- storage/posts/x-2094963381220622638/b27fd36b45441e9f/manifest.json
- storage/repositories/ai-fange/microduck-build-tutorial/versions/49678215d0b40529522772a40c06c216390449dd/manifest.json
- storage/repositories/vottivott/microduck-playground/versions/f010ef1cefcad49c05c20a4a78f840af83a643b9/manifest.json
discovery_urls:
- https://x.com/tspy/status/2094963381220622638?s=46
- https://x.com/tspy/status/2096238855519453662?s=46
- https://x.com/tspy/status/2096864229689294867?s=46
- https://x.com/tspy/status/2097282485659021813?s=46
- https://x.com/hannesvonessen/status/2099258223333171542?s=46
---

# Microduck 复刻、训练与硬件资料

## Overview

这组来源围绕 Pollen Robotics 的 Microduck 小型双足机器人，涵盖官方运行时、强化学习训练、硬件板卡，以及社区复刻、装配和实验。主线是“仿真训练策略 → 导出 ONNX → 机器人运行时执行”；社区仓库提供不同硬件实现、装配资料和实验。各仓库不是同一个官方发行物，尤其 Raspberry Pi / OpenRB 的 FanGe 教程与官方 Radxa / HAT 方案应分开看。

## Category

Robotics / Embodied AI

## Source

- Official runtime: https://github.com/pollen-robotics/microduck
- Official policy-training repository: https://github.com/pollen-robotics/microduck_rl
- Official hardware board: https://github.com/pollen-robotics/elec_RPI_Robot_HAT
- Community reconstruction: https://github.com/fanhao375/microduck-replica
- Companion CAD repository: https://github.com/fanhao375/microduck-replica-cad
- Independent build tutorial: https://github.com/AI-FanGe/Microduck-build-tutorial
- Independent RL experiments: https://github.com/Vottivott/microduck-playground
- X DIY article and source archive: https://x.com/tspy/status/2094963381220622638?s=46
- X 3D assembly-viewer demo: https://x.com/tspy/status/2096238855519453662?s=46
- X series index: https://x.com/tspy/status/2096864229689294867?s=46
- X build-tutorial recommendation: https://x.com/tspy/status/2097282485659021813?s=46
- X training-repository recommendation: https://x.com/hannesvonessen/status/2099258223333171542?s=46
- X discovery capture: `robotics/2026-09-02-123900-x-tspy-20622638.md`

## Repository README Summary

以下按实际归档 commit 阅读 README。README 中的功能、硬件规格和演示均为仓库自述；本次完成 Git 镜像与文档阅读，没有安装、训练或运行真机。

### Official runtime

[Pollen Robotics README at d7560ef](https://github.com/pollen-robotics/microduck/blob/d7560ef059c73fab4177eb247c1774013f6feb9/README.md) 将该仓库称为机器人的运行时，描述约 25 cm、800 g、Rockchip RK3566、50 Hz 控制循环和 15 个舵机；还列出策略运行、游戏手柄、相机、更新与回滚等功能。README 指向 `microduck_rl` 负责策略训练与 ONNX 导出。这些是 README 自述，不是本机或实机验证结果。

### Official RL training

[microduck_rl README at b02fdea](https://github.com/pollen-robotics/microduck_rl/blob/b02fdea4902c2b93b7d34a83a6f05da4ececb7d3/README.md) 自述使用 MuJoCo Warp / mjlab 和 PPO 训练策略，并导出供官方运行时加载的 ONNX。仓库列出行走、起身、坐立、地面拾取、踢球、翻滚及轮滑等任务。README 说明本地训练需要 CUDA GPU；也描述 Hugging Face Jobs 运行选项。策略训练和硬件部署均未在本机复现。

### Official RPI Robot HAT

[HAT README at 4478fdf](https://github.com/pollen-robotics/elec_RPI_Robot_HAT/blob/4478fdfb0d6c6766110776bfed44316884e94e52/README.md) 自述这是一块适配小型机器人及 Raspberry Pi Zero 尺寸的板卡，集成 IMU、Dynamixel TTL / RS-485 接口、音频和扩展连接器，并说明 5–28 V 供电范围。README 列出多版 KiCad 设计变更；实际 Microduck 接线与所需板卡修订应以硬件文档为准。

### Community reconstruction and CAD

[microduck-replica README at 60c7a87](https://github.com/fanhao375/microduck-replica/blob/60c7a87ade422d713ed5cb282338e5a0007a82e2/README.md) 自述从官方 MJCF / 网格重建装配结构、爆炸图和部件资料，并说明官方硬件只部分开放：HAT 有独立官方仓库，`imu_to_dxl` 板未公开。其 README 指向 [独立 CAD 仓库](https://github.com/fanhao375/microduck-replica-cad)，因此一并归档。

[CAD README at 1214bc6](https://github.com/fanhao375/microduck-replica-cad/blob/1214bc668cc5bff4b33cd2b35729cfa6e3ee7583/README.md) 自述提供 XL330 与飞特 HD-1910 两种 SolidWorks 版本、装配说明、BOM、组件图和打印工程；SolidWorks 压缩包放在 GitHub Releases，不在 Git 历史中。仓库 README 明确提示其 Git 跟踪的 3MF 还是较早版本，未含 v2.1 合体轮胎。本次归档的是完整 Git 镜像及 README，未下载 333–343 MB 的 Release CAD 压缩包，因此不代表可直接打印的 CAD 资料已完整保存。

### Independent community projects

[AI-FanGe build tutorial README at 4967821](https://github.com/AI-FanGe/Microduck-build-tutorial/blob/49678215d0b40529522772a40c06c216390449dd/README.md) 自述提供 Raspberry Pi Zero 2 W、OpenRB-150、IMU、舵机和预构建镜像的部署/装配路线，并分有训练环境目录。这与官方 RK3566 / Radxa 方案不同，应按该项目自己的硬件表和版本操作。

[Vottivott playground README at f010ef1](https://github.com/Vottivott/microduck-playground/blob/f010ef1cefcad49c05c20a4a78f840af83a643b9/README.md) 明确称其为独立实验项目、不是 Pollen Robotics 官方发行版；展示仿真策略实验和可打印附件。README 对部分实验标注尚未做硬件测试，不能把模拟结果当作真机能力。

## X DIY Article: Captured Content

原文介绍约 25 cm 的 Microduck、15 个 Dynamixel 舵机（14 个动作由策略控制，嘴部舵机独立）、IMU / 舵机状态输入、50 Hz ONNX 策略循环，以及从上游模型还原装配、BOM、布线和校准的步骤。文章强调开始时先用少量舵机、接口板和限流电源做台架检查，再扩展整机；附有机械、电气、软件和真机检查清单。完整原帖文本、10 张图片和 1 段视频已归档于 `storage/posts/x-2094963381220622638/b27fd36b45441e9f/`。

其他 X 收藏提供一个可交互结构查看器、系列索引、装机教程和训练实验入口。该查看器在线实现没有独立代码仓库，本卡只保留发现链接；其演示当前可用性未验证。

## Verified Facts

- 七个 Git 仓库均已保存完整 Git 镜像、固定 commit、README 快照和归档清单；清单分别位于 `storage/repositories/` 对应 owner/repo 的 `versions/<commit>/manifest.json`。
- Microduck DIY 原帖正文与显示的 10 张图片、1 段视频已保存，并由归档清单记录附件 SHA256；帖子作者与显示时间来自原帖页面。
- README 中所述硬件参数、训练任务、安装命令、实验结果和 CAD 状态均为来源自述；未运行代码、未下载训练模型、未进行硬件测试。

## Analysis

- 可复刻流程由多仓库共同组成，不等同于单一 `microduck-replica` 仓库：官方运行时和策略训练、官方 HAT、社区装配重建、独立 CAD 发布附件各自负责不同内容。
- 不同复刻路线的主控、舵机数量与总线实现不同。把 FanGe 的 Raspberry Pi / OpenRB 方案和官方 Radxa / HAT 方案混用，可能造成接线、ID 映射和运行时不匹配；应选择一个版本后按该版本 BOM / 说明执行。
- Git 镜像成功不等于已具备完整可打印资料：CAD Release 包未纳入本次归档；3MF 版本提示也需要在实际下载前复核。
- RL 仓库面向训练，README 要求 CUDA GPU；策略推理与训练不是同一环境要求。没有实机与数值验证，不能据 README 演示认定复刻机器人可直接达到描述性能。

## Unknowns and Limits

- `microduck-replica-cad` 的 SolidWorks / STEP Release 文件未归档，MakerWorld 在线版本未检查。
- X 提到的在线 3D assembly viewer 没有代码仓库；其应用实现与当前可用性未验证。
- 仓库未在本机安装或运行；训练、控制时序、硬件兼容、装配公差和真机步态均未验证。
- 许可证按各仓库文件与 README 分别确认；不同仓库内的代码、模型和图纸许可范围可能不同，本卡不把整个生态概括为单一许可证。

## Relation To My Research

- 与 robotics / sim-to-real、低成本双足机器人、仿真策略部署、硬件逆向和可复现装配资料相关。
- 与 `robotics/microduck` 相关的正式记录统一由本卡承接，避免为同一生态重复建卡。

## Next Action

- [ ] 如需实际打印或装机，再单独保存并校验 `microduck-replica-cad` 对应版本的 Release 压缩包。
- [ ] 如需训练或部署，先明确采用官方或社区硬件路线，再核对舵机型号、供电、ID、策略观测/动作契约和许可证。

## Graph Relations

以下关系来自归档 README 的自述；社区实验与性能数据没有本机复核。

```knowledge-graph
{
  "nodes": [
    {"id":"project:pollen-robotics/microduck","label":"Microduck 官方运行时","type":"project"},
    {"id":"project:pollen-robotics/microduck_rl","label":"Microduck RL","type":"project"},
    {"id":"project:pollen-robotics/elec_RPI_Robot_HAT","label":"RPI Robot HAT","type":"project"},
    {"id":"project:fanhao375/microduck-replica","label":"Microduck 复刻","type":"project"},
    {"id":"project:fanhao375/microduck-replica-cad","label":"Microduck CAD","type":"project"},
    {"id":"project:AI-FanGe/Microduck-build-tutorial","label":"FanGe Microduck build tutorial","type":"project"},
    {"id":"project:Vottivott/microduck-playground","label":"Microduck Playground","type":"project"},
    {"id":"concept:reinforcement-learning","label":"强化学习策略","type":"concept"},
    {"id":"concept:robot-assembly","label":"机器人装配与 CAD","type":"concept"},
    {"id":"hardware:dynamixel","label":"Dynamixel 舵机","type":"hardware"}
  ],
  "edges": [
    {"source":"project:pollen-robotics/microduck","target":"project:pollen-robotics/microduck_rl","relation":"加载其导出的策略","status":"source_claim","evidence":"https://github.com/pollen-robotics/microduck/blob/d7560ef059c73fab4177eb247c1774013f6feb9/README.md"},
    {"source":"project:pollen-robotics/microduck_rl","target":"concept:reinforcement-learning","relation":"训练与导出策略","status":"source_claim","evidence":"https://github.com/pollen-robotics/microduck_rl/blob/b02fdea4902c2b93b7d34a83a6f05da4ececb7d3/README.md"},
    {"source":"project:pollen-robotics/elec_RPI_Robot_HAT","target":"hardware:dynamixel","relation":"提供舵机连接接口","status":"source_claim","evidence":"https://github.com/pollen-robotics/elec_RPI_Robot_HAT/blob/4478fdfb0d6c6766110776bfed44316884e94e52/README.md"},
    {"source":"project:fanhao375/microduck-replica","target":"concept:robot-assembly","relation":"根据公开仿真模型重建装配资料","status":"source_claim","evidence":"https://github.com/fanhao375/microduck-replica/blob/60c7a87ade422d713ed5cb282338e5a0007a82e2/README.md"},
    {"source":"project:fanhao375/microduck-replica","target":"project:fanhao375/microduck-replica-cad","relation":"引用独立 CAD 文件仓库","status":"source_claim","evidence":"https://github.com/fanhao375/microduck-replica/blob/60c7a87ade422d713ed5cb282338e5a0007a82e2/README.md"},
    {"source":"project:AI-FanGe/Microduck-build-tutorial","target":"project:pollen-robotics/microduck","relation":"基于 Microduck 的独立装机与部署路线","status":"source_claim","evidence":"https://github.com/AI-FanGe/Microduck-build-tutorial/blob/49678215d0b40529522772a40c06c216390449dd/README.md"},
    {"source":"project:Vottivott/microduck-playground","target":"project:pollen-robotics/microduck_rl","relation":"独立实验延续其训练项目","status":"source_claim","evidence":"https://github.com/Vottivott/microduck-playground/blob/f010ef1cefcad49c05c20a4a78f840af83a643b9/README.md"}
  ]
}
```


## Capture Provenance

- `robotics/2026-09-05-225500-x-tspy-19453662.md`


## Capture Provenance

- `robotics/2026-09-07-173400-x-tspy-89294867.md`


## Capture Provenance

- `robotics/2026-09-08-223400-x-tspy-59021813.md`


## Capture Provenance

- `robotics/2026-09-14-112200-x-hannesvonessen-33171542.md`

## X 回复补充：训练与仿真

作者在 DIY 贴的回复中发布了单目训练流程文章，补充了 MuJoCo 并行环境、PPO 训练、checkpoint 选择、ONNX 导出、Mac 上的交互仿真和场景验收。作者报告使用 RTX 4090 训练、Mac mini 做仿真；尚未独立验证。文章开头关于 Hugging Face 被 NVIDIA 收购的句子没有核实依据，可能是玩笑，不作为事实。

- 作者文章：https://x.com/tspy/status/2095728806971806133
- 评论上下文归档：storage/posts/x-2094963381220622638/comment-context.md
