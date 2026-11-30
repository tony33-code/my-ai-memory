---
record_kind: topic_summary
reader_include: true
checked: 2026-11-30
summary: >-
  汇总具身机器人、视觉建图、机械臂与嵌入式设备资料，区分感知、硬件、学习路径和生物启发仿真的证据。
related_cards:
  - robotics/lingbot-map.md
  - robotics/rebot-devarm.md
  - robotics/robotics-engineer-six-month-roadmap.md
  - robotics/stackchan.md
  - papers/eon-virtual-embodied-fruit-fly.md
  - tools/esp-labs-web.md
  - tools/muse-gadget-sdk.md
---

# 具身机器人：从感知与硬件到学习路线

现有资料覆盖机器人视觉、机械臂、桌面设备、嵌入式实验和神经模型仿真，适合按“要解决的机器人问题”选资料。它们不是同一套可直接拼装的技术栈：视觉建图输出场景与位姿，机械臂资料对应不同电机版本，桌面机器人和设备 SDK 侧重交互，论文则研究受神经连接组约束的仿真行为。

| 目标 | 对应资料 | 使用时先核对 |
| --- | --- | --- |
| 从普通视频恢复场景和相机轨迹 | [LingBot-Map](../robotics/lingbot-map.md) | 论文和仓库报告的速度、精度不能替代同数据集对比 |
| 选开源机械臂并接入 ROS/仿真软件 | [reBot-DevArm](../robotics/rebot-devarm.md) | 先选 B601-DM 或 B601-RS，再核对 BOM 和 SDK 对应版本 |
| 认识机器人学习的知识顺序 | [六个月路线图](../robotics/robotics-engineer-six-month-roadmap.md) | 把它当资源清单；完成周期和就业效果没有验证 |
| 学习微控制器或做桌面交互设备 | [ESP32-S3 实验指南](../tools/esp-labs-web.md)、[StackChan](../robotics/stackchan.md)、[Muse Gadgets SDK](../tools/muse-gadget-sdk.md) | 核对目标板卡、固件、舵机及通信接口 |
| 研究神经模型与身体仿真闭环 | [Eon 虚拟果蝇](../papers/eon-virtual-embodied-fruit-fly.md) | 当前控制还经过低维输出和模仿学习控制器 |

建议先写清输入和输出（例如视频到地图、关节指令到动作），再选匹配的硬件与软件版本。实体设备的装配、电气安全、控制频率和实机动作需要单独验收；仿真、演示网页与实际硬件结果不能互相代替。

**证据范围**　2026-11-30 核对上述正式卡片及其固定版本资料。路线图和项目能力按来源说明记录；卡片中的本机运行与实机验证状态仍以各自说明为准。
