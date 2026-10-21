---
type: github
status: processed
created: 2026-10-10
record_kind: knowledge_card
card_id: trendradar
subcategory: "内容运营与创作者工具"
graph_include: true
summary: >-
  TrendRadar 是 README 自述的热点聚合与新闻分析工具，汇集多平台热榜和 RSS，提供关键词过滤、推送、AI 分析/翻译及 MCP 查询本地新闻数据。固定 commit 的源码完整归档；完整镜像约 1.90 GB，按 100 MB 规则仅保留最新 commit，当前快照约 10.35 MB。
key_points:
  - "固定归档 commit 为 657094ed6a527441b917e16d9497fc8435ed091d；原完整镜像 1,899,188,477 字节，已清除 Git 历史，仅保留该 commit。"
  - "README 自述支持多平台热榜、RSS、关键词过滤、通知、AI 翻译/筛选/分析和 MCP；MCP 分析本地已积累数据，不直接查询实时网络。"
  - "固定版本 README 标示 v6.11.0，LICENSE 为 GPL-3.0；服务源、模型与通知配置需要用户自行提供。"
  - "归档 manifest 标记源码完整、无子模块；未安装或运行，数据源兼容性和部署效果未验证。"
repositories:
  - https://github.com/sansan0/TrendRadar
archive_manifests:
  - storage/repositories/sansan0/trendradar/versions/657094ed6a527441b917e16d9497fc8435ed091d/manifest.json
discovery_urls:
  - https://github.com/sansan0/TrendRadar
---

# TrendRadar：热点聚合、过滤与 MCP 分析

## Overview

固定版本 README 将 TrendRadar 描述为轻量热点助手，可聚合多个平台热榜及 RSS，通过关键词过滤生成新闻报告和通知，并提供 AI 分析、翻译与 MCP 查询能力。README 声明 MCP 分析依赖本地已积累的新闻数据，不直接查询网络实时数据；上述功能为项目自述，未在本机运行验证。

## Category

软件与开发工具 / 内容运营与创作者工具

## Source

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

## Repository Description

README 自述的功能包括多平台热榜与 RSS 聚合、关键词筛选、定时抓取、多渠道通知、AI 智能筛选和翻译、分析报告及 MCP 客户端接入。部署选项包括本地运行、Docker、GitHub Actions 和静态网页发布。README 列出的版本为 v6.11.0，MCP 版本标记为 v4.1.1。

README 描述的 MCP 工具用于检索和分析本地 `output` 目录中已有的新闻数据；没有先收集到的数据不能作为实时新闻查询。AI 功能需要用户配置服务和密钥，通知渠道也需要相应账号或 webhook。README 提醒不要把密码或 token 直接写入会上传到 GitHub 的配置文件。

## Verified Facts

- 固定 commit 为 `657094ed6a527441b917e16d9497fc8435ed091d`。manifest 标记 `complete: true`，没有子模块；仅记录了按体积策略移除历史的警告。
- 归档前 Git 镜像大小为 1,899,188,477 字节，超过 100,000,000 字节阈值。历史已移除，当前仅保留该固定 commit；归档后镜像为 10,346,609 字节。
- manifest 记录 `archive_mode: git-shallow-snapshot`、`history_archived: false` 和 `lfs_objects_retained: 0`。根目录树包含 `LICENSE`，未发现 `.gitattributes` 或 `.gitmodules`。
- 固定版本根 `LICENSE` 为 GNU General Public License version 3；README 的徽标和许可证章节也标为 GPL-3.0。
- 热榜来源、AI 分析、MCP 查询范围与部署路径均来自 README 自述，未独立验证。

## Analysis

它把新闻发现、关键词筛选、报告和推送整合为可自托管的数据流程，也提供面向本地新闻数据的 MCP 接口。它可作为信息输入和热点发现工具的参考；数据新鲜度取决于采集计划、第三方来源及网络可用性，MCP 的本地数据查询不应误当作实时搜索。

## Unknowns and Limits

- 未安装或运行；抓取平台、RSS 解析、通知渠道和 MCP 客户端的当前兼容性未实测。
- 热榜接口、RSS 源、第三方数据服务及 GitHub Actions 可能变化；README 中的服务能力不保证持续可用。
- AI 分析依赖用户选择的模型、密钥和本地积累数据；成本、准确性和隐私处理未验证。
- 归档只保留当前固定 commit，不包含此前 Git 历史；README 和代码文件本身已包含在快照中。

## Relation To My Research

- 与个人知识输入、热点发现和 MCP 本地检索相关；可比较它的周期性采集/筛选与当前由用户触发的 Inbox 处理流程。

## Research Value and Risks

参考价值中等。功能覆盖从采集到推送和本地分析；主要限制是依赖外部数据源、AI 服务及账号配置，且归档按大仓库策略不保留 Git 历史。使用前需检查凭据存储、数据来源和实际服务兼容性。

## Next Action

- [ ] 如要试用，先用测试数据和隔离配置验证热点来源、关键词过滤、历史数据 MCP 查询与通知；避免把密钥提交到仓库。
- [ ] 依据项目 GPL-3.0 许可证评估分发或改编方式。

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
