---
type: github
status: processed
created: 2026-10-10
record_kind: knowledge_card
card_id: huobao-drama
subcategory: "AI 视频与动画制作"
graph_include: true
summary: >-
  Huobao Drama 是 README 自述的 AI 短剧生产平台，覆盖剧本整理、角色与场景素材、分镜拆解、视频生成和成片拼接，并提供 Web、自建和桌面部署方式。固定 commit 的源码完整归档；外部模型服务依赖、许可和运行效果需按实际用途核查，本机未运行。
key_points:
  - "固定归档 commit 为 26de7df59806588e98e103a21bd0bfd26d4a55a6；Git 镜像 66,212,567 字节，保留 415 个提交。"
  - "README 自述内置剧本改写、角色/场景提取、分镜拆解和提示词生成等 Agent，并支持多厂商文本、图片和视频模型。"
  - "固定版本 LICENSE 为 CC BY-NC-SA 4.0；README 标注署名、非商业和相同方式共享要求。"
  - "完整性清单无警告且无子模块；未部署或运行，媒体质量、费用、安全性和服务可靠性未验证。"
repositories:
  - https://github.com/chatfire-AI/huobao-drama
archive_manifests:
  - storage/repositories/chatfire-ai/huobao-drama/versions/26de7df59806588e98e103a21bd0bfd26d4a55a6/manifest.json
discovery_urls:
  - https://github.com/chatfire-AI/huobao-drama
---

# 火宝短剧：AI 短剧生成平台

## Overview

固定版本简体中文 README 将 Huobao Drama 描述为 TypeScript 全栈短剧制作平台，涵盖剧本整理、角色和场景设计、分镜拆解、视频生成与整集拼接。以下功能和部署说明属于 README 自述，本次未安装或运行。

## Category

软件与开发工具 / AI 视频与动画制作

## Source

- Repository: https://github.com/chatfire-AI/huobao-drama
- Discovery URL: https://github.com/chatfire-AI/huobao-drama
- Capture record: `tools/2026-10-10-014800-github-chatfire-ai-huobao-drama.md`
- Archived code: `storage/repositories/chatfire-ai/huobao-drama/mirror.git`
- Captured commit: `26de7df59806588e98e103a21bd0bfd26d4a55a6`
- Chinese README: https://github.com/chatfire-AI/huobao-drama/blob/26de7df59806588e98e103a21bd0bfd26d4a55a6/README.zh-CN.md
- License: https://github.com/chatfire-AI/huobao-drama/blob/26de7df59806588e98e103a21bd0bfd26d4a55a6/LICENSE
- Archive manifest: `storage/repositories/chatfire-ai/huobao-drama/versions/26de7df59806588e98e103a21bd0bfd26d4a55a6/manifest.json`
- Checked: 2026-10-20; manifest reports complete, with no warnings or submodules. Mirror size is 66,212,567 bytes and history contains 415 commits; below the 100,000,000-byte threshold, history is retained.
- Access: fixed-commit README, license and code mirror are available; no deployment or runtime validation was performed.

## Repository Description

README 自述的生产流程包括剧本改写、提取角色/场景/道具、拆解分镜、生成图片与视频提示词、批量生成视频，以及使用 FFmpeg 拼接和处理字幕。README 列出四个 Mastra Agent：`script_rewriter`、`extractor`、`storyboard_breaker` 和 `prompt_generator`。

固定版本 README 列出的环境要求为 Node.js 20+ 和 npm 9+。技术栈包括 Nuxt 3、Vue 3、TypeScript、Hono、Drizzle ORM、Mastra、better-sqlite3 和 Electron。README 自述文本、图片、视频模型可配置多个厂商；AI 能力需要用户在设置中配置对应服务。项目提供开发、自建部署、Docker 和桌面端说明。

## Verified Facts

- 固定 commit 为 `26de7df59806588e98e103a21bd0bfd26d4a55a6`。归档 manifest 标记 `complete: true`，`warnings` 与 `submodules` 均为空。
- Git 镜像大小为 66,212,567 字节，共 415 个提交；低于 100,000,000 字节阈值，因此保留历史。
- 固定 commit 根目录包含 `LICENSE`，文本标明 Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International（CC BY-NC-SA 4.0）。README 同样标注该许可证，并说明署名、非商业性使用和相同方式共享条件。
- 多模型支持、短剧生成流程、内置 FFmpeg/FFprobe、桌面端与部署能力为 README 自述；未在本机独立验证。

## Analysis

该项目把多步内容创作流程与角色、分镜和媒体生成任务整合在一个应用中，可作为 AI 短剧工作流案例。由于平台依赖外部模型服务，部署成本、数据处理方式和生成质量需要结合具体服务配置及代码进一步评估。许可条款应按原文和实际使用方式核对。

## Unknowns and Limits

- 未安装、部署或运行；构建成功率、媒体质量、性能与升级体验未验证。
- 未审计模型密钥存储、生成媒体访问控制、上传内容处理或服务器安全。
- README 所列厂商、模型和版本可能变化；固定 commit 的说明不保证当前服务端仍支持相同配置。
- API 服务成本、服务可用性和不同模型输出质量尚未实测。

## Relation To My Research

- 可与 OpenMontage、AI 视频制作 Skills 等项目对比媒体生成工作流、Agent 可编辑性和外部服务依赖。

## Research Value and Risks

参考价值中等。它提供从剧本到成片的集成流程参考；实际部署前应验证外部模型接入、数据与密钥保护，并确认 CC BY-NC-SA 4.0 对目标用途的要求。

## Next Action

- [ ] 如需试用，先用隔离环境和非敏感测试素材验证安装、模型调用、媒体存储与导出流程。
- [ ] 分享或复用代码和改编内容前，按固定版本 LICENSE 核对署名、非商业与相同方式共享条款。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:chatfire-ai/huobao-drama", "label": "火宝短剧", "type": "project"},
    {"id": "concept:ai-drama-production", "label": "AI 短剧生产工作流", "type": "concept"},
    {"id": "feature:drama-production-agents", "label": "剧本、角色与分镜 Agent", "type": "feature"},
    {"id": "feature:multi-provider-media-generation", "label": "多厂商图片与视频生成", "type": "feature"},
    {"id": "technology:nuxt-hono-mastra", "label": "Nuxt、Hono 与 Mastra", "type": "technology"},
    {"id": "license:cc-by-nc-sa-4.0", "label": "CC BY-NC-SA 4.0", "type": "license"}
  ],
  "edges": [
    {"source": "project:chatfire-ai/huobao-drama", "target": "concept:ai-drama-production", "relation": "README 将项目定位为从剧本到视频成片的短剧生产平台", "status": "source_claim", "evidence": "https://github.com/chatfire-AI/huobao-drama/blob/26de7df59806588e98e103a21bd0bfd26d4a55a6/README.zh-CN.md"},
    {"source": "project:chatfire-ai/huobao-drama", "target": "feature:drama-production-agents", "relation": "README 自述内置剧本改写、信息提取、分镜拆解和提示词生成 Agent", "status": "source_claim", "evidence": "https://github.com/chatfire-AI/huobao-drama/blob/26de7df59806588e98e103a21bd0bfd26d4a55a6/README.zh-CN.md"},
    {"source": "project:chatfire-ai/huobao-drama", "target": "feature:multi-provider-media-generation", "relation": "README 自述文本、图片和视频能力可配置多个厂商", "status": "source_claim", "evidence": "https://github.com/chatfire-AI/huobao-drama/blob/26de7df59806588e98e103a21bd0bfd26d4a55a6/README.zh-CN.md"},
    {"source": "project:chatfire-ai/huobao-drama", "target": "technology:nuxt-hono-mastra", "relation": "README 将 Nuxt、Hono 和 Mastra 列入项目技术栈", "status": "source_claim", "evidence": "https://github.com/chatfire-AI/huobao-drama/blob/26de7df59806588e98e103a21bd0bfd26d4a55a6/README.zh-CN.md"},
    {"source": "project:chatfire-ai/huobao-drama", "target": "license:cc-by-nc-sa-4.0", "relation": "固定版本 LICENSE 标明 CC BY-NC-SA 4.0", "status": "verified", "evidence": "https://github.com/chatfire-AI/huobao-drama/blob/26de7df59806588e98e103a21bd0bfd26d4a55a6/LICENSE"}
  ]
}
```
