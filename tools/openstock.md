---
type: github
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: openstock
subcategory: "金融信息与市场工具"
graph_include: true
summary: "OpenStock 是开源股票行情与看板应用，不提供经纪服务或投资建议；行情可能延迟，实际功能取决于数据源配置。"
key_points:
- "技术栈包括 Next.js、React、TypeScript、MongoDB 和多个行情/图表服务。"
- "外部 API、定时任务和数据源均需自行配置。"
- "归档版本许可为 AGPL-3.0；本机未构建或运行。"
repositories:
- https://github.com/open-dev-society/openstock
archive_manifests:
- storage/repositories/open-dev-society/openstock/versions/b1999adbef0ef07a075a712ab062b0d08ac72fbf/manifest.json
discovery_urls:
- https://x.com/fhwofjow51260/status/2100569731522781650?s=46
---

# OpenStock

## 项目要点

OpenStock 是面向个人投资者的股票信息与市场情绪仪表盘，把公司资料、财务数据、图表和 watchlist 放在一个网页应用中，也可选接新闻、社交平台与预测市场信息。使用者配置 Finnhub 等数据服务并选择关注标的，获得搜索、公司查看和市场概览；附加数据依赖各自配置。

- 功能列有股票搜索、个人 watchlist、公司资料和财务信息、TradingView 图表、市场概览，以及可选的 Reddit、X、新闻和 Polymarket 情绪信息。
- 项目要求欢迎邮件会使用 Gemini，另有每周新闻邮件流程；原 X 帖把邮件摘要描述为每日生成，二者频率不一致，项目文档标为每周摘要。
- 快速启动需要 Node.js 20+、MongoDB 连接和 Finnhub API key；邮件、Gemini、Adanos 与生产部署的 Inngest 等配置按功能需要提供。

## 判断

行情能力和费用取决于 Finnhub 等数据源及各项服务的额度。X 帖提到的“12000+ Star”是发帖时的数据，会随时间变化。

## 限制

- 实时行情准确度和数据供应商条款未核验。

## 相关项目

- 通用数据应用与 AI 摘要工作流案例；与机器人/Agent 研究关联较低。

## 评论补充

评论区提到的多服务配置已与仓库文档核对；其他评论属于个人投资经历，不作为项目能力证据。

## 来源

- Repository: https://github.com/open-dev-society/openstock
- Discovery URL: https://x.com/fhwofjow51260/status/2100569731522781650?s=46
- Capture record: tools/2026-09-18-091300-x-fhwofjow51260-22781650.md
- Comment context: storage/posts/x-2100569731522781650/comment-context.md; reply: https://x.com/BTC_MillionUSD/status/2100767430142525572
- Archived code: storage/repositories/open-dev-society/openstock/mirror.git
- Captured commit: b1999adbef0ef07a075a712ab062b0d08ac72fbf
- Checked: 2026-10-16
- Access: 固定 commit 的完整 Git 镜像与根 README 已归档
