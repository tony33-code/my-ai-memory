---
type: github
status: processed
created: 2026-10-10
record_kind: knowledge_card
card_id: trendradar
subcategory: "内容运营与创作者工具"
graph_include: true
summary: "TrendRadar 定时聚合多平台热榜和 RSS，提供关键词筛选、推送及本地新闻 MCP 查询；模型、数据源和通知需自行配置，MCP 不查实时网络。"
key_points:
- "AI 筛选、分析与翻译取决于用户配置的模型和本地已采集新闻。"
- "归档版本为 v6.11.0，许可为 GPL-3.0。"
repositories:
  - https://github.com/sansan0/TrendRadar
archive_manifests:
  - storage/repositories/sansan0/trendradar/versions/657094ed6a527441b917e16d9497fc8435ed091d/manifest.json
discovery_urls:
  - https://github.com/sansan0/TrendRadar
---

# TrendRadar：热点聚合、过滤与 MCP 分析

## 项目要点

TrendRadar 用于聚合热点新闻、按关键词过滤并通过通知或 MCP 提供整理结果，适合持续跟踪指定主题。用户配置新闻源、过滤词和通知渠道后启动采集；Agent 查询的是已经写入 `output` 的数据，因此结果时效取决于采集任务而非实时联网搜索。

可本地运行，也支持 Docker、GitHub Actions 和静态网页发布。MCP 只查询 `output` 目录里已经采集的新闻，不能当作实时搜索；AI 模型、新闻源和通知渠道需自行配置。密码和 token 应放在不会上传到 GitHub 的配置中。

## 核实结果

- 固定版本根 `LICENSE` 为 GNU General Public License version 3；README 的徽标和许可证章节也标为 GPL-3.0。
- 热榜来源、AI 分析和部署兼容性未独立验证。

## 判断

它把新闻发现、关键词筛选、报告和推送整合为可自托管的数据流程，也提供面向本地新闻数据的 MCP 接口。它可作为信息输入和热点发现工具的参考；数据新鲜度取决于采集计划、第三方来源及网络可用性，MCP 的本地数据查询不应误当作实时搜索。

## 限制

- 未安装或运行；抓取平台、RSS 解析、通知渠道和 MCP 客户端的当前兼容性未实测。
- 热榜接口、RSS 源、第三方数据服务及 GitHub Actions 可能变化；项目的服务能力不保证持续可用。
- AI 分析依赖用户选择的模型、密钥和本地积累数据；成本、准确性和隐私处理未验证。


## 相关项目

- 与个人知识输入、热点发现和 MCP 本地检索相关；可比较它的周期性采集/筛选与当前由用户触发的 Inbox 处理流程。

## 来源

- Repository: https://github.com/sansan0/TrendRadar
- Discovery URL: https://github.com/sansan0/TrendRadar
- Capture record: `tools/2026-10-10-020200-github-sansan0-trendradar.md`
- Archived code: `storage/repositories/sansan0/trendradar/mirror.git`
- Captured commit: `657094ed6a527441b917e16d9497fc8435ed091d`
- README: https://github.com/sansan0/TrendRadar/blob/657094ed6a527441b917e16d9497fc8435ed091d/README.md
- License: https://github.com/sansan0/TrendRadar/blob/657094ed6a527441b917e16d9497fc8435ed091d/LICENSE
- Archive manifest: `storage/repositories/sansan0/trendradar/versions/657094ed6a527441b917e16d9497fc8435ed091d/manifest.json`
- Checked: 2026-10-20; manifest reports `complete: true`, no submodules, and a history-retention warning required by the size policy. Full mirror measured 1,899,188,477 bytes; its Git history was removed and only the fixed commit remains. Current mirror size is 10,346,609 bytes. The manifest reports zero retained LFS objects.
- Access: fixed-commit source files and README are available; no installation, feed collection or MCP validation was performed.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:sansan0/trendradar", "label": "TrendRadar", "type": "project"},
    {"id": "concept:news-trend-monitoring", "label": "热点与新闻聚合", "type": "concept"},
    {"id": "feature:keyword-filter-and-notifications", "label": "关键词筛选与多渠道通知", "type": "feature"},
    {"id": "feature:local-news-mcp-analysis", "label": "基于本地新闻数据的 MCP 分析", "type": "feature"},
    {"id": "license:gpl-3.0", "label": "GNU General Public License v3", "type": "license"}
  ],
  "edges": [
    {"source": "project:sansan0/trendradar", "target": "concept:news-trend-monitoring", "relation": "README 将项目描述为聚合多平台热榜和 RSS 的热点助手", "status": "source_claim", "evidence": "https://github.com/sansan0/TrendRadar/blob/657094ed6a527441b917e16d9497fc8435ed091d/README.md"},
    {"source": "project:sansan0/trendradar", "target": "feature:keyword-filter-and-notifications", "relation": "README 自述支持关键词过滤、新闻报告和多渠道通知", "status": "source_claim", "evidence": "https://github.com/sansan0/TrendRadar/blob/657094ed6a527441b917e16d9497fc8435ed091d/README.md"},
    {"source": "project:sansan0/trendradar", "target": "feature:local-news-mcp-analysis", "relation": "README 自述 MCP 分析本地积累的新闻数据，不直接查询实时网络", "status": "source_claim", "evidence": "https://github.com/sansan0/TrendRadar/blob/657094ed6a527441b917e16d9497fc8435ed091d/README.md"},
    {"source": "project:sansan0/trendradar", "target": "license:gpl-3.0", "relation": "固定版本 LICENSE 标明 GNU GPL version 3", "status": "verified", "evidence": "https://github.com/sansan0/TrendRadar/blob/657094ed6a527441b917e16d9497fc8435ed091d/LICENSE"}
  ]
}
```
