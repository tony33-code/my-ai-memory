---
type: github
status: processed
created: 2026-10-07
---

# Jumper：22 自由度蟹形机器人 AI 工具链

## Overview

README 将 Jumper 描述为 22 自由度蟹形机器人及其 AI 工具链，可通过 coding assistant 设计外观并导出 .skin、训练/回放运动并导出 .app，以及生成场景并导出 .map。仓库还链接到硬件、训练教程和 Colab 工作流。

## Category

机器人与强化学习

## Source

- Project: https://github.com/KingKongRobotics/jumper
- Capture record: `robotics/2026-10-07-194500-github-kingkongrobotics-jumper.md`
- Reviewed: 2026-10-15; repository README and available project/license documentation.

## Technology

- 主要为 Python；训练链路基于 mjlab、rsl_rl、MuJoCo 和 MuJoCo Warp。维护者自有内容采用 Apache-2.0；第三方资源和生成结果分别遵循各自条款。

## Architecture

- 仓库含任务、场景、RL 训练、脚本与部署包；另有 jumper-design 仓库承接外观和场景资产。README 区分了训练、回放、策略导出和控制器打包流程。

## Relation To My Research

- 与机器人强化学习、动作策略导出和 sim-to-real 工具链相关；可作为真实小型机器人如何连接代码 Agent、仿真训练和部署的案例。

## Evaluation

高。材料不仅展示提示词入口，也链接训练教程、部署包与依赖项目。当前只审阅仓库说明，没有硬件、仿真环境或模型权重，因此训练效果和实体机器人表现仍未验证。

## Next Action

- [ ] 阅读 docs/PROJECT_GUIDE.md、docs/TUTORIAL.md 与 deploy/README.md；先确认硬件、仿真依赖和训练资源需求。
