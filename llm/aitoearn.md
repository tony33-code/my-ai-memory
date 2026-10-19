---
type: github
status: processed
created: 2026-10-02
---

# AiToEarn：AI 内容营销与分发 Agent 平台

## Overview

仓库将 AiToEarn 定位为 OPC、创作者和品牌的 AI 内容营销平台，围绕 Monetize、Publish、Engage、Create 四类能力：内容任务结算、跨平台排期发布、浏览器互动与评论回复、图文/视频生成。README 列出抖音、小红书、B站、TikTok、YouTube、Instagram、X 等渠道。

## Category

LLM / Agent

## Source

- Project: https://github.com/yikart/AiToEarn
- Capture record: `llm/2026-10-02-223300-github-yikart-aitoearn.md`
- Reviewed: 2026-10-15; repository README and available project/license documentation.

## Technology

- GitHub 元数据标注 TypeScript；README 标注 Node.js 20.18.x，采用 pnpm monorepo，提供 Web、Docker、自建和 AI 助手接入方式；LICENSE 为 MIT。实际生成和平台操作依赖外部模型服务、API Key 及平台授权。

## Architecture

- 从 README 和根目录可确认它包含多个后端应用、前端/演示与部署配置；Agent 能力按创作、发布、互动和变现环节组织。具体线上可用渠道与功能受服务端/API配置影响。

## Relation To My Research

- 适合作为“多 Agent 串联内容生产与分发”的产品参考；若以后研究自动化发布、社媒运营或内容变现，可再挑一个不触碰真实账号的模块阅读。

## Evaluation

中。README 给出具体产品链路和多种部署方式，但平台覆盖、自动化成功率和变现结果均为项目自述，本次没有部署、连接平台或验证付费服务。涉及账号授权与批量互动时要先检查平台规则和凭据存储方式。

## Next Action

- [ ] 先看 README 的 Docker/本地开发说明、部署配置和 API Key 要求；不要把真实社媒账号接入未审阅的自动化流程。
