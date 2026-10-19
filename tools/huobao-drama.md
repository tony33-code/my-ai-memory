---
type: github
status: processed
created: 2026-10-10
---

# 火宝短剧：AI 短剧生成平台

## Overview

README 将 Huobao Drama 描述为从剧本整理、角色/场景设计、分镜拆分到视频生成与成片拼接的一体化短剧制作平台，包含角色和素材管理、批量视频任务以及可编辑的 Agent skills。

## Category

软件与开发工具

## Source

- Project: https://github.com/chatfire-AI/huobao-drama
- Capture record: `tools/2026-10-10-014800-github-chatfire-ai-huobao-drama.md`
- Reviewed: 2026-10-15; repository README and available project/license documentation.

## Technology

- Node.js 20+、npm 9+；前端 Nuxt 3/Vue 3/TypeScript，后端 Hono、Drizzle ORM、Mastra agents 与 SQLite，桌面端 Electron。README 称 FFmpeg/ffprobe 通过 npm 包提供。LICENSE 为 CC BY-NC-SA 4.0，非商业许可。

## Architecture

- frontend/、backend/、desktop/、data/ 分层；Agent skill 和提示词可在 UI 中配置；生成资源与 SQLite 数据保存到项目数据目录。视频与图像模型依赖外部 provider/API。

## Relation To My Research

- 适合关注 AI Agent 参与创意流程和多模型媒体管线；可和 Hypit、OpenMontage 对比控制边界、可编辑性与服务依赖。

## Evaluation

中高。提供从剧本到视频的明确模块拆分和桌面/自建方式；但模型服务费用、输出质量、数据安全及实际部署可靠性均未验证。非商业许可是重要约束。

## Next Action

- [ ] 先阅读 LICENSE、README 的 provider/API 配置与部署文档；确认非商业范围后再考虑本地试运行。
