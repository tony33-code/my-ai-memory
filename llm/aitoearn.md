---
type: github
status: processed
created: 2026-10-02
record_kind: knowledge_card
card_id: aitoearn
subcategory: 内容运营与创作者工具
graph_include: true
summary: AiToEarn 面向创作者与品牌提供 AI 内容运营平台；渠道自动化和变现效果未独立验证。
key_points:
  - 工作流包括内容创作、社交平台发布排期、互动运营和推广任务结算。
  - 可通过网站、OpenClaw、AI 助手、Docker 或源码使用；部分集成需要 API key。
  - 发布和互动依赖外部平台授权及服务配置；本机未连接真实账号。
repositories:
- https://github.com/yikart/aitoearn
archive_manifests:
- storage/repositories/yikart/aitoearn/versions/3581f511293236044e56fad67958cfcea0def6b5/manifest.json
discovery_urls:
- https://github.com/yikart/AiToEarn
---

# AiToEarn：AI 内容营销与分发 Agent 平台

## 项目要点

AiToEarn 把内容生成、社交平台发布、互动运营和商家推广结算放在同一平台，服务于创作者与品牌的内容营销流程。用户可从创作和草稿开始，继续安排发布与互动，再查看推广任务结算；各环节由下列模块和渠道组成，实际平台接入情况以限制说明为准。

Monetize 提供商家推广任务与按 CPS/CPE/CPM 结算；Publish 支持多平台内容分发和日历排期；Engage 通过浏览器插件执行点赞、收藏、关注、评论回复及品牌监测；Create 支持视频、图文与批量草稿生成。项目包含抖音、小红书、快手、哔哩哔哩、视频号、公众号、TikTok、YouTube、Facebook、Instagram、Threads、X、Pinterest 和 LinkedIn。

项目包含网站直接使用、OpenClaw、Claude/Cursor 等助手、Docker 部署和源码开发五种入口；部分集成路径需要 API Key。运行要求包括 Node.js 20.18.x、pnpm workspace；Docker 部署需另行配置。功能、平台覆盖和变现流程未在本机验证。

## 核实结果

- 根目录 package.json 标注 Node.js 20.18.x；仓库包含 pnpm workspace 和 Docker 配置。
- 固定 commit 的 LICENSE 为 MIT。
- 发布、互动、平台覆盖和变现效果未在本机部署、接入账号或独立验证。

## 判断

该项目把内容创作、社交分发、互动和推广任务结算放进同一产品链路，适合研究多 Agent 如何连接内容生产与渠道运营。实际能力依赖服务端/API 配置、外部模型、平台凭据和授权；不能把项目宣称的变现效果当作已验证结果。

## 限制

- 未安装或运行；未连接真实社交账号，也未测试任何发布、互动、生成或交易功能。
- README 的渠道支持、自动化成功率、变现结果及服务端限制未独立核实。

## 相关项目

- 与 [AI 视频制作 Skills 与 SaaS 工作流](ai-video-production-skills-saas-workflow.md)、[Muse 抖音 30 天实验](muse-douyin-30-day-experiment.md)相关；可对照工具能力、渠道授权和实际运营数据。

## 来源

- Repository: https://github.com/yikart/AiToEarn
- Capture record: `llm/2026-10-02-223300-github-yikart-aitoearn.md`
- Captured commit: 3581f511293236044e56fad67958cfcea0def6b5
- README: https://github.com/yikart/AiToEarn/blob/3581f511293236044e56fad67958cfcea0def6b5/README.md
- Archived code mirror: `storage/repositories/yikart/aitoearn/mirror.git`
- Archive manifest: `storage/repositories/yikart/aitoearn/versions/3581f511293236044e56fad67958cfcea0def6b5/manifest.json`
- Checked: 2026-10-20; complete mirror, 59 README files, no warnings or submodules

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:yikart/aitoearn", "label": "AiToEarn", "type": "project"},
    {"id": "concept:ai-content-marketing", "label": "AI 内容营销", "type": "concept"},
    {"id": "concept:social-media-publishing", "label": "社交平台发布与互动", "type": "concept"},
    {"id": "concept:content-monetization", "label": "内容推广任务与变现", "type": "concept"}
  ],
  "edges": [
    {"source": "project:yikart/aitoearn", "target": "concept:ai-content-marketing", "relation": "README 将其定位为面向 OPC、创作者与品牌的 AI 内容营销平台", "status": "source_claim", "evidence": "https://github.com/yikart/AiToEarn/blob/3581f511293236044e56fad67958cfcea0def6b5/README.md"},
    {"source": "project:yikart/aitoearn", "target": "concept:social-media-publishing", "relation": "README 描述多平台发布排期与浏览器互动运营", "status": "source_claim", "evidence": "https://github.com/yikart/AiToEarn/blob/3581f511293236044e56fad67958cfcea0def6b5/README.md"},
    {"source": "project:yikart/aitoearn", "target": "concept:content-monetization", "relation": "README 描述推广任务及 CPS/CPE/CPM 结算", "status": "source_claim", "evidence": "https://github.com/yikart/AiToEarn/blob/3581f511293236044e56fad67958cfcea0def6b5/README.md"}
  ]
}
```
