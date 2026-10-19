---
type: github
status: processed
created: 2026-10-10
---

# OpenMontage：由 Agent 编排的视频生产系统

## Overview

README 将其描述为 agent-first 开源视频制作系统：用户给出主题或参考视频后，coding assistant 读取流程清单和阶段技能，调用工具生成研究、脚本、旁白、素材、字幕及视频，并在创作决策处等待用户确认。仓库列出动画、纪录片拼接、播客剪辑、本地化等 pipeline。

## Category

软件与开发工具

## Source

- Project: https://github.com/calesthio/OpenMontage
- Agent guide: https://github.com/calesthio/OpenMontage/blob/main/AGENT_GUIDE.md
- Provider guide: https://github.com/calesthio/OpenMontage/blob/main/docs/PROVIDERS.md
- Capture record: `tools/2026-10-10-015800-github-calesthio-openmontage.md`
- Reviewed: 2026-10-15; repository README and available project/license documentation.

## Technology

- Python 3.10+、Node.js 18+、FFmpeg 和 AI coding assistant；`make setup` 安装依赖。README 提到可选图像/视频/语音/音乐 provider。LICENSE 为 AGPL-3.0。

## Architecture

- YAML manifest 定义阶段、工具、审阅标准和成功门槛；Markdown skills 说明执行方法；Python 工具调用 provider；状态/决策/成本快照支持断点续作；交付前做多项媒体校验。

## Relation To My Research

- 适合作为多个创作 Agent、可审阅流程、断点续作和 provider 选择的工程案例；可以和 Hypit 对比“Agent 是编排者”与“Skill 执行入口”。

## Evaluation

高。README 对人工审批、质量闸门和状态恢复有清晰说明；但多数能力需要外部 API 和本地媒体依赖，本次未运行，也未验证最终视频质量。

## Next Action

- [ ] 先读 AGENT_GUIDE.md、docs/PROVIDERS.md 和具体 pipeline；在准备好 FFmpeg、模型密钥及可授权素材后再做小样例。
