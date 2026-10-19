---
type: github
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: openstock
subcategory: "金融信息与市场工具"
graph_include: true
summary: >-
  OpenStock 是一个开源股票市场信息应用，README 将其定位为昂贵市场平台的替代品，同时说明它不是证券经纪商且行情可能延迟。它可参考看板和数据接入结构，实际功能依赖数据源和配置。
key_points:
  - "项目聚合股票信息，不提供经纪服务或投资建议。"
  - "行情可能延迟，多个外部 API 与定时任务需要自行配置。"
  - "归档版本为 AGPL-3.0；本机未进行构建或运行验证。"
repositories:
- https://github.com/open-dev-society/openstock
archive_manifests:
- storage/repositories/open-dev-society/openstock/versions/b1999adbef0ef07a075a712ab062b0d08ac72fbf/manifest.json
discovery_urls:
- https://x.com/fhwofjow51260/status/2100569731522781650?s=46
---

# OpenStock

## Overview

OpenStock 是 Open Dev Society 发布的开源股票市场应用。README 将其定位为对昂贵市场平台的开源替代品，并说明它不是证券经纪商；行情可能因数据供应商和配置而延迟。

## Category

开发工具 / 金融市场数据应用

## Source

- Repository: https://github.com/open-dev-society/openstock
- Discovery URL: https://x.com/fhwofjow51260/status/2100569731522781650?s=46
- Capture record: tools/2026-09-18-091300-x-fhwofjow51260-22781650.md
- Archived code: storage/repositories/open-dev-society/openstock/mirror.git
- Captured commit: b1999adbef0ef07a075a712ab062b0d08ac72fbf
- Checked: 2026-10-16
- Access: 固定 commit 的完整 Git 镜像与根 README 已归档

## Repository Description

以下为 README 自述，固定版本：[README](https://github.com/open-dev-society/openstock/blob/b1999adbef0ef07a075a712ab062b0d08ac72fbf/README.md)。

- 技术栈包括 Next.js 15、React 19、TypeScript、MongoDB、Better Auth、Finnhub、TradingView widgets、Inngest 和 Nodemailer。
- 功能列有股票搜索、个人 watchlist、公司资料和财务信息、TradingView 图表、市场概览，以及可选的 Reddit、X、新闻和 Polymarket 情绪信息。
- README 说明欢迎邮件会使用 Gemini，另有每周新闻邮件流程；原 X 帖把邮件摘要描述为每日生成，二者频率不一致，按 README 标注为每周摘要。
- 快速启动需要 Node.js 20+、MongoDB 连接和 Finnhub API key；邮件、Gemini、Adanos 与生产部署的 Inngest 等配置按功能需要提供。
- README 声明项目采用 AGPL-3.0，并提醒公开部署或修改时遵守许可证要求。

## Verified Facts

- 固定 commit 和 README 链接：[commit](https://github.com/open-dev-society/openstock/tree/b1999adbef0ef07a075a712ab062b0d08ac72fbf)、[README](https://github.com/open-dev-society/openstock/blob/b1999adbef0ef07a075a712ab062b0d08ac72fbf/README.md)。
- README 明确提示行情数据可能延迟，且应用不是证券经纪商或投资建议。
- 评论提醒 Finnhub、Gemini、Adanos、邮件和定时任务需要分别配置；与 README 的环境变量和集成清单相符。评论上下文：storage/posts/x-2100569731522781650/comment-context.md；回复：https://x.com/BTC_MillionUSD/status/2100767430142525572。

## Analysis

项目提供股票信息聚合界面和可配置的数据服务，不等同于无条件免费的实时行情：数据提供方、API 配置和相关服务可能带来额度或功能限制。X 帖的“12000+ Star”和每日摘要描述是发帖时的来源自述；Star 数会变化，README 也未支持每日摘要频率。

## Unknowns and Limits

- 本地未安装、构建或运行项目，也未核对实时行情准确度和供应商条款。
- 具体功能是否可用取决于环境变量、数据供应商和外部服务。
- 不构成投资建议。

## Relation To My Research

- 通用数据应用与 AI 摘要工作流案例；与机器人/Agent 研究关联较低。

## Research Value and Risks

中：可参考股票看板、外部数据接入和定时邮件摘要的项目结构。需注意数据延迟、第三方 API 配置、AGPL-3.0 许可和金融信息边界。

## Next Action

- [ ] 若需复现，先在隔离环境核对 README 的 Node.js、MongoDB、Finnhub 与可选 API 配置。

## Comment Context

评论区对多服务配置的提醒已核对 README，并保留回复直链。其他评论属于个人投资经历，不作为项目能力证据。
