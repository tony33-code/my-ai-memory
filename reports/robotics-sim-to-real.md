---
record_kind: topic_summary
reader_include: true
checked: 2026-11-30
summary: >-
  比较 Microduck 与 Jumper 的强化学习训练、策略导出和硬件部署证据，帮助选择仿真到实机的验证路线。
related_cards:
  - robotics/microduck-replication.md
  - robotics/jumper.md
---

# 机器人强化学习从仿真到实机

如果目标是部署 **Microduck**，以官方训练仓库和官方运行时为起点，再按所选硬件版本核对关节、传感器和电机接口。如果目标是研究**策略怎样打包成可部署应用**，可以参考 Jumper 的训练、回放和部署 bundle。Jumper 文档仍将 RKNN 板端推理和实际电机总线列为待验证。 [Microduck 知识卡片](../robotics/microduck-replication.md) · [Jumper 知识卡片](../robotics/jumper.md)

**证据范围**　2026-11-30 核对两张正式卡片及本地归档的固定版本项目资料。下表的实现和运行结果来自项目文档。

| 路线 | 训练与回放 | 导出与部署 | 采用前要确认 |
| --- | --- | --- | --- |
| Microduck 官方 | `microduck_rl` 用 mjlab、MuJoCo Warp 和 PPO；文档要求 CUDA GPU，提供回放入口 | 导出 ONNX，由官方运行时加载。RK3566 运行时文档描述 50 Hz 控制循环 | 若采用社区复刻，分别核对主控、舵机总线、关节顺序和观测。 [训练 README][microduck-train] · [运行时 README][microduck-runtime] · [复刻来源与版本](../robotics/microduck-replication.md) |
| Jumper | 项目指南描述 MuJoCo Warp GPU 与原生 MuJoCo CPU 后端；Colab 文档覆盖训练、续训和回放 | 可导出 ONNX 与 `layout.json`；部署 bundle 打包策略和控制映射 | 板端 RKNN 和 1 kHz 控制循环实际驱动电机总线仍待验证。 [项目指南][jumper-guide] · [Colab 说明][jumper-colab] · [Jumper 知识卡片](../robotics/jumper.md) |

## 决策依据

1. **先定机器版本，再选策略。** Microduck 官方运行时与社区 Raspberry Pi／OpenRB 路线的硬件接口不同。复刻时先确定 BOM、舵机总线、关节 ID 和观测定义，再决定是复用策略还是重新训练。两个项目都能导出 ONNX，但模型输入、输出和控制映射要逐项匹配目标机器。 [Microduck 复刻卡片](../robotics/microduck-replication.md) · [Jumper 导出说明][jumper-colab]
2. **用回放指标决定是否推进到部署。** Jumper 文档的 500 次迭代样例仍处于课程等级 0，线速度跟踪误差约 0.195，晋级阈值为 0.105。这个样例适合验证训练和导出流程，选部署检查点还需看任务指标和回放表现。 [Jumper Colab 样例][jumper-colab-example] · [Jumper 知识卡片](../robotics/jumper.md)
3. **把板端推理和电机控制列为两个验收项。** 先比对导出模型在目标运行环境下的输出，再确认关节映射、限位、控制周期和异常停机。对 Jumper，现有证据到宿主侧 bundle 检查；对社区版 Microduck，以对应硬件在台架上的结果为准。 [Jumper 项目指南][jumper-guide] · [Microduck 复刻卡片](../robotics/microduck-replication.md)

[microduck-train]: https://github.com/pollen-robotics/microduck_rl/blob/b02fdea4902c2b93b7d34a83a6f05da4ececb7d3/README.md
[microduck-runtime]: https://github.com/pollen-robotics/microduck/blob/d7560ef059c73fab4177eb247c1774013f6feb9d/README.md
[jumper-guide]: https://github.com/KingKongRobotics/jumper/blob/b2e58669848a3ba4f209597cd6bebdfe9d0533a4/docs/PROJECT_GUIDE.zh.md
[jumper-colab]: https://github.com/KingKongRobotics/jumper/blob/b2e58669848a3ba4f209597cd6bebdfe9d0533a4/docs/COLAB.zh.md
[jumper-colab-example]: https://github.com/KingKongRobotics/jumper/blob/b2e58669848a3ba4f209597cd6bebdfe9d0533a4/docs/COLAB.zh.md#L123-L132
