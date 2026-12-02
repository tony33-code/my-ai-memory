---
type: github
status: processed
created: 2026-12-03
card_id: brightdata-mcp
subcategory: MCP 与 Agent 工具
graph_include: true
summary: Bright Data MCP 将网页搜索、页面抓取、平台数据采集与远程浏览器操作接入 MCP 客户端。
key_points:
- 固定 README 描述 31 个工具，覆盖搜索/抓取、预置 scraper、商业搜索、浏览器自动化和 ChatGPT 回答采集。
- 可连接托管服务或本地 npx 服务器；两种方式都需要 Bright Data API token。
- 固定版本 README 列有月度免费额度和按量价格；这些是该 commit 的服务声明，使用前应核对当前价格。
repositories:
- https://github.com/brightdata/brightdata-mcp
archive_manifests:
- storage/repositories/brightdata/brightdata-mcp/versions/b2713bdcf64bc1428d0254b670666b9405833fc1/manifest.json
record_kind: knowledge_card
discovery_urls:
- https://github.com/brightdata/brightdata-mcp
---

# Bright Data MCP

## 功能与部署

该仓库提供以 Model Context Protocol 暴露的网页数据接口。README 将工具分为通用搜索与页面提取、平台预置 scraper、商业搜索、远程浏览器会话和 ChatGPT 回答采集；抓取目标包括公开网页与多个平台的数据。仓库同时描述托管 MCP URL 和通过 `npx @brightdata/mcp` 启动的本地方式。上述功能与覆盖范围来自固定版本 README。

## 使用边界

README 说明 `web_fetch` 不执行页面 JavaScript；需要交互的页面走远程浏览器工具。长页面按字符分段读取，单页超过 20 MB 会被拒绝。README 在 commit `b2713bd` 中写明每月 5,000 次免费请求及超额按量价格，这些价格和额度只代表该版本文档内容。

## 来源

- Repository: https://github.com/brightdata/brightdata-mcp
- Discovery URL: https://github.com/brightdata/brightdata-mcp
- README: https://github.com/brightdata/brightdata-mcp/blob/b2713bdcf64bc1428d0254b670666b9405833fc1/README.md
- Package metadata: https://github.com/brightdata/brightdata-mcp/blob/b2713bdcf64bc1428d0254b670666b9405833fc1/package.json
- License: https://github.com/brightdata/brightdata-mcp/blob/b2713bdcf64bc1428d0254b670666b9405833fc1/LICENSE
- Capture record: `llm/2026-12-02-175038.md`
- Archived code: `storage/repositories/brightdata/brightdata-mcp/`
- Commit: `b2713bdcf64bc1428d0254b670666b9405833fc1`
- Checked: 2026-12-03
- Archive: complete, 93 tracked paths; no LFS objects or submodules.
- Not installed or connected to a live Bright Data account during this review.

## Graph Relations

```knowledge-graph
{
  "nodes": [
    {
      "id": "project:brightdata/brightdata-mcp",
      "label": "Bright Data MCP",
      "type": "project"
    },
    {
      "id": "protocol:mcp",
      "label": "Model Context Protocol",
      "type": "protocol"
    },
    {
      "id": "service:bright-data-scraper-api",
      "label": "Bright Data Web Scraper API",
      "type": "service"
    },
    {
      "id": "interface:remote-browser",
      "label": "远程浏览器会话",
      "type": "interface"
    }
  ],
  "edges": [
    {
      "source": "project:brightdata/brightdata-mcp",
      "target": "protocol:mcp",
      "relation": "README 将服务描述为通过 MCP 暴露 Bright Data 工具",
      "status": "source_claim",
      "evidence": "https://github.com/brightdata/brightdata-mcp/blob/b2713bdcf64bc1428d0254b670666b9405833fc1/README.md"
    },
    {
      "source": "project:brightdata/brightdata-mcp",
      "target": "service:bright-data-scraper-api",
      "relation": "README 描述可发现并运行预置平台 scraper",
      "status": "source_claim",
      "evidence": "https://github.com/brightdata/brightdata-mcp/blob/b2713bdcf64bc1428d0254b670666b9405833fc1/README.md"
    },
    {
      "source": "project:brightdata/brightdata-mcp",
      "target": "interface:remote-browser",
      "relation": "README 描述远程浏览器导航和页面交互工具",
      "status": "source_claim",
      "evidence": "https://github.com/brightdata/brightdata-mcp/blob/b2713bdcf64bc1428d0254b670666b9405833fc1/README.md"
    }
  ]
}
```
