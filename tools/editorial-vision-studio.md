---
type: github
status: processed
created: 2026-10-10
---

# Editorial Vision Studio：AI 图像视觉导演 Skill

## Overview

README 将 Editorial Vision Studio 定位为 AI 图像的视觉规划工作流：先明确用途和视觉语言，再选择 preset、规划版面/字体/色盘，输出供图像模型使用的请求；还包括产图后评分和有限轮次的目标修正。

## Category

软件与开发工具

## Source

- Project: https://github.com/Yu-0312/editorial-vision-studio
- Capture record: `tools/2026-10-10-020400-github-yu-0312-editorial-vision-studio.md`
- Reviewed: 2026-10-15; repository README and available project/license documentation.

## Technology

- 以 Codex skill、提示词、preset、styles/layouts 和模型 adapters 为主；README 说明可把请求适配到 GPT Image、Flux、Ideogram 等工具。仓库 LICENSE 为 MIT；具体生图仍由外部工具提供。

## Architecture

- 目录分为 agents、prompts、presets、styles、layouts、adapters、recovery、spec 等；通过视觉方向、生成请求、评分和恢复策略形成迭代流程。

## Relation To My Research

- 可与 Sweety Image Art Direction 组合：前者负责生成前的视觉方向和结构，后者侧重编辑目标与成图偏差检查。

## Evaluation

中。文档把风格规划拆成结构化模块，并强调跨图片保持视觉系统；预设效果和多模型适配尚未在我的环境测试。

## Next Action

- [ ] 先阅读 SKILL.md 和一个 preset，选一张测试图验证风格规划、输出 prompt 和生成模型之间的差异。
