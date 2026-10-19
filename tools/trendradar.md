---
type: github
status: processed
created: 2026-10-10
---

# TrendRadar：热点聚合、过滤与 MCP 分析

## Overview

TrendRadar 聚合多个平台热榜和 RSS，通过关键词配置筛选并生成新闻报告/通知；README 还列出 AI 分析、翻译、Docker/静态网页部署与 MCP 客户端接入。

## Category

软件与开发工具

## Source

- Project: https://github.com/sansan0/TrendRadar
- Capture record: `tools/2026-10-10-020200-github-sansan0-trendradar.md`
- Reviewed: 2026-10-15; repository README and available project/license documentation.

## Technology

- pyproject.toml 标注 Python 3.12+；依赖包含 requests、PyYAML、feedparser、FastMCP、LiteLLM 等。Docker 与通知渠道可选；LICENSE 为 GPL-3.0。

## Architecture

- Python CLI/服务抓取并处理新闻源，配置文件控制平台、关键词和过滤；结果可通过多种通知方式推送，MCP server 供兼容客户端查询/分析，网页端可生成静态报告。

## Relation To My Research

- 与个人知识输入、热点发现和 MCP 检索相关；未来可比较它的采集/筛选与当前由用户触发的 GitHub Inbox 流程。

## Evaluation

中高。功能和部署路径较具体，且 README 提醒 AI 功能需要本地新闻数据；平台源、通知配置和模型密钥需要用户自备。热榜抓取稳定性、数据时效和当前兼容性未验证。

## Next Action

- [ ] 阅读快速开始、配置详解和 MCP 文档；先用测试数据验证关键词过滤与报告，再决定是否连接真实通知渠道。
