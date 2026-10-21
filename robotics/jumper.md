---
type: github
status: processed
created: 2026-10-07
record_kind: knowledge_card
card_id: jumper
graph_include: true
summary: >-
  Jumper 仓库为一台自述 22 自由度的蟹形机器人提供 MuJoCo 强化学习训练、回放、策略导出与部署工具；外观和场景创作依赖另一个独立的 jumper-design 仓库。归档固定在 2026-10-12 的 commit，保留最新代码树但不保留 Git 历史。文档描述的仿真与 Colab 流程不等同于实机验证。
key_points:
  - "README 将目标机器人描述为 22 自由度蟹形机器人，训练依赖 mjlab、rsl_rl、MuJoCo 与 MuJoCo Warp。"
  - "项目指南称 .skin 目前仅用于展示、导入地图仅支持回放，RKNN 板端推理与 1 kHz 实机电机控制尚未验证。"
  - "Colab 文档自述的 500 次迭代示例仍在 curriculum level 0，线速度跟踪误差约 0.195，高于 0.105 晋级阈值。"
  - "jumper-design 是独立仓库，不是 Jumper 的子模块；本卡只归档并索引 KingKongRobotics/jumper。"
archive_manifests:
  - storage/repositories/kingkongrobotics/jumper/versions/b2e58669848a3ba4f209597cd6bebdfe9d0533a4/manifest.json
repositories:
  - https://github.com/KingKongRobotics/jumper
discovery_urls:
  - https://github.com/KingKongRobotics/jumper
---

# Jumper：蟹形机器人训练、仿真与部署工具链

## 概览

Jumper 的 README 将项目描述为一台 22 自由度蟹形机器人及其 AI 工具链，覆盖动作训练、仿真回放、策略导出和 `.app` bundle 打包。外观与场景创作链接到另一个 `jumper-design` 仓库。训练技术栈包括 mjlab、rsl_rl、MuJoCo 和 MuJoCo Warp。

这张卡片总结固定 commit 的仓库 README 和项目文档，以下项目能力与实验数据均标注为仓库文档自述，未在本机复现。

## 仓库自述的事实

- 项目指南描述同一任务、奖励和 PPO 代码可运行于 MuJoCo Warp GPU 后端和原生 MuJoCo CPU 后端；策略可与 Rust controller 汇合，打包为包含模型、控制映射和运行时的 bundle。
- 训练入口包含任务列举、训练与回放命令；Colab 工作流说明新训、续训、检查点备份、ONNX 导出和仿真视频回放。
- 项目指南明确列出集成限制：`.skin` 目前只用于展示，Train 没有 `.skin` 加载器；导入 `.map` 只支持回放，不支持在地图上训练。
- 项目指南称 RKNN 推理尚未在板端验证，1 kHz controller 循环尚未真正驱动电机总线。仿真结果、bundle 检查和真实硬件验证是不同证据。
- Colab 文档自述其示例 `model_499.pt` 仍在课程等级 0，线速度跟踪误差约 0.195，高于 0.105 的课程晋级阈值；文档提醒 500 次迭代本身不代表步态收敛。
- LICENSE 对维护者拥有权利的项目内容采用 Apache-2.0；NOTICE 为第三方代码与素材列出各自许可证，不能把仓库许可证视为第三方内容或生成产物的统一许可。

## 归档与来源

- GitHub 仓库：[KingKongRobotics/jumper](https://github.com/KingKongRobotics/jumper)
- 固定 commit：[`b2e58669848a3ba4f209597cd6bebdfe9d0533a4`](https://github.com/KingKongRobotics/jumper/commit/b2e58669848a3ba4f209597cd6bebdfe9d0533a4)；commit 时间为 2026-10-12。
- README：[固定版本中文 README](https://github.com/KingKongRobotics/jumper/blob/b2e58669848a3ba4f209597cd6bebdfe9d0533a4/README.zh.md)；其他本地保存文档见项目指南、工作流、Colab、LICENSE 与 NOTICE。
- 本地源码镜像：`storage/repositories/kingkongrobotics/jumper/mirror.git`；manifest：`storage/repositories/kingkongrobotics/jumper/versions/b2e58669848a3ba4f209597cd6bebdfe9d0533a4/manifest.json`。
- 依据 100 MB（100,000,000 字节）保留规则，镜像只含这个 commit；commit 树和连通性校验通过。最新代码树仍约 235 MB，因此单 commit 镜像仍超过门槛。未发现子模块或 LFS 对象。
- 发现记录：`robotics/2026-10-07-194500-github-kingkongrobotics-jumper.md`（DingTalk 收藏链接）。
- `jumper-design` 由 README 和工作流文档指向，是独立仓库且不属于本次代码归档；需要检索其外观、场景或 LFS 资产时应单独归档和核实。

## 分析判断

Jumper 的主要价值在于把机器人任务、强化学习训练、仿真回放和部署 bundle 放到同一条工具链中。它适合用来研究仿真策略如何走向部署，但仓库自述不能证明当前策略已经收敛，也不能证明不同 GPU、板端 NPU 或实体机器人上的行为正确。

## 待验证

- 本卡未安装依赖、运行训练或测试，也未在 Colab、RKNN 板卡或实体机器人上复现文档结果。
- README 中的 `.skin` 与 `.map` 创作体验还涉及未归档的 `jumper-design` 仓库；本次归档不能覆盖该仓库的实现、LFS 资源或当前规则。
- 文档列出的 Colab、CUDA、PyTorch 和 Python 环境属于该固定版本的项目说明；实际可用性需按运行时重新验证。

## Graph Relations

```knowledge-graph
{
  "nodes": [
    {"id":"project:jumper","label":"KingKongRobotics Jumper","type":"project"},
    {"id":"robot:jumper-22dof","label":"Jumper 22 自由度蟹形机器人","type":"robot"},
    {"id":"tool:mjlab","label":"mjlab","type":"tool"},
    {"id":"tool:rsl-rl","label":"rsl_rl","type":"tool"},
    {"id":"tool:mujoco","label":"MuJoCo","type":"tool"},
    {"id":"tool:mujoco-warp","label":"MuJoCo Warp","type":"tool"},
    {"id":"project:jumper-design","label":"jumper-design","type":"project"},
    {"id":"format:jumper-app","label":"Jumper .app bundle","type":"file_format"},
    {"id":"result:jumper-colab-demo","label":"Colab 500 次迭代示例","type":"training_result"},
    {"id":"topic:hardware-validation","label":"实体硬件验证","type":"validation_boundary"}
  ],
  "edges": [
    {"source":"project:jumper","target":"robot:jumper-22dof","relation":"README 将其描述为 22 自由度蟹形机器人项目","status":"source_claim","evidence":"https://github.com/KingKongRobotics/jumper/blob/b2e58669848a3ba4f209597cd6bebdfe9d0533a4/README.zh.md"},
    {"source":"project:jumper","target":"tool:mjlab","relation":"训练基于 mjlab","status":"source_claim","evidence":"https://github.com/KingKongRobotics/jumper/blob/b2e58669848a3ba4f209597cd6bebdfe9d0533a4/README.zh.md"},
    {"source":"project:jumper","target":"tool:rsl-rl","relation":"训练基于 rsl_rl","status":"source_claim","evidence":"https://github.com/KingKongRobotics/jumper/blob/b2e58669848a3ba4f209597cd6bebdfe9d0533a4/README.zh.md"},
    {"source":"project:jumper","target":"tool:mujoco","relation":"训练与仿真使用原生 MuJoCo 后端","status":"source_claim","evidence":"https://github.com/KingKongRobotics/jumper/blob/b2e58669848a3ba4f209597cd6bebdfe9d0533a4/docs/PROJECT_GUIDE.zh.md"},
    {"source":"project:jumper","target":"tool:mujoco-warp","relation":"项目指南称 MuJoCo Warp 是主要 GPU 训练后端","status":"source_claim","evidence":"https://github.com/KingKongRobotics/jumper/blob/b2e58669848a3ba4f209597cd6bebdfe9d0533a4/docs/PROJECT_GUIDE.zh.md"},
    {"source":"project:jumper","target":"project:jumper-design","relation":"外观和场景工作流使用独立仓库","status":"source_claim","evidence":"https://github.com/KingKongRobotics/jumper/blob/b2e58669848a3ba4f209597cd6bebdfe9d0533a4/docs/WORKFLOWS.md"},
    {"source":"project:jumper","target":"format:jumper-app","relation":"文档描述将策略与 controller 打包为 .app","status":"source_claim","evidence":"https://github.com/KingKongRobotics/jumper/blob/b2e58669848a3ba4f209597cd6bebdfe9d0533a4/README.zh.md"},
    {"source":"project:jumper","target":"result:jumper-colab-demo","relation":"Colab 文档报告示例仍在 level 0 且跟踪误差高于晋级阈值","status":"source_claim","evidence":"https://github.com/KingKongRobotics/jumper/blob/b2e58669848a3ba4f209597cd6bebdfe9d0533a4/docs/COLAB.zh.md"},
    {"source":"project:jumper","target":"topic:hardware-validation","relation":"项目指南称 RKNN 板端推理和真实电机总线尚未验证","status":"source_claim","evidence":"https://github.com/KingKongRobotics/jumper/blob/b2e58669848a3ba4f209597cd6bebdfe9d0533a4/docs/PROJECT_GUIDE.zh.md"}
  ]
}
```
