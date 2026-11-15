---
type: github
status: processed
created: 2026-11-15
record_kind: knowledge_card
card_id: modern-web-guidance
subcategory: Agent
graph_include: true
summary: Modern Web Guidance 为编码 Agent 提供可检索的现代 Web API、CSS、性能与无障碍参考，并附 CLI；仓库包含遥测和自报评测数据。
key_points:
- CLI 支持安装、搜索、提取主题指南和扫描旧式 API，README 称内容覆盖 250 项现代 Web 功能。
- README 声明代码采用 Apache-2.0、指南内容采用 CC-BY-4.0；遥测可通过 DISABLE_TELEMETRY=1 关闭。
- 项目公布的 Agent 评测结果来自项目自述，未在本机复跑。
repositories:
- https://github.com/GoogleChrome/modern-web-guidance
- https://github.com/googlechrome/modern-web-guidance
archive_manifests:
- storage/repositories/googlechrome/modern-web-guidance/versions/4dd968349e54ca45a05dd5c818fb035c9054b022/manifest.json
discovery_urls:
- https://github.com/GoogleChrome/modern-web-guidance
---

# Modern Web Guidance

## 项目要点

Modern Web Guidance 是一套供编码 Agent 查询和调用的 Web 开发指南及 CLI。固定 README 介绍了现代浏览器 API、CSS 与布局、性能、无障碍和 WebMCP 等主题；工具提供 `install`、`search`、`retrieve`、`legacy-scan` 命令，方便把指南加入 Agent 工作流或检查旧式 API。[固定版本 README](https://github.com/GoogleChrome/modern-web-guidance/blob/4dd968349e54ca45a05dd5c818fb035c9054b022/README.md)

项目 README 称指南覆盖 250 项功能，并报告了 Agent 任务评测数据；这些数量和评测结果是项目自述。本次未安装 CLI 或独立复跑评测。

README 说明遥测记录安装次数、Agent 名称、指南 ID 和搜索查询，不记录原始提示词；可设置 `DISABLE_TELEMETRY=1` 关闭。README 分别将代码标为 Apache-2.0、指南内容标为 CC-BY-4.0。

## 限制

资料对应固定 commit `4dd968349e54ca45a05dd5c818fb035c9054b022`。实际 Agent 效果和评测数据未独立验证；使用时需按代码与指南各自的许可处理。

## 来源

- Repository: https://github.com/GoogleChrome/modern-web-guidance
- Capture records: `llm/2026-11-14-220705.md`; `llm/2026-11-14-220712.md`（同一 URL 的重复采集）
- Archived code: `storage/repositories/googlechrome/modern-web-guidance/`
- Commit: `4dd968349e54ca45a05dd5c818fb035c9054b022`
- Archive manifest: `storage/repositories/googlechrome/modern-web-guidance/versions/4dd968349e54ca45a05dd5c818fb035c9054b022/manifest.json`
- Checked: 2026-11-15

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:googlechrome/modern-web-guidance", "label": "Modern Web Guidance", "type": "project"},
    {"id": "concept:agent-skills", "label": "编码 Agent 指南", "type": "concept"},
    {"id": "concept:web-platform", "label": "现代 Web 平台", "type": "concept"}
  ],
  "edges": [
    {"source": "project:googlechrome/modern-web-guidance", "target": "concept:agent-skills", "relation": "为编码 Agent 提供可检索指南", "status": "source_claim", "evidence": "https://github.com/GoogleChrome/modern-web-guidance/blob/4dd968349e54ca45a05dd5c818fb035c9054b022/README.md"},
    {"source": "project:googlechrome/modern-web-guidance", "target": "concept:web-platform", "relation": "覆盖现代 Web API、CSS、性能和无障碍主题", "status": "source_claim", "evidence": "https://github.com/GoogleChrome/modern-web-guidance/blob/4dd968349e54ca45a05dd5c818fb035c9054b022/README.md"}
  ]
}
```
