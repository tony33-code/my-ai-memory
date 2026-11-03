---
type: github
status: processed
created: 2026-10-19
record_kind: knowledge_card
card_id: harness2
graph_include: true
summary: "Google Research 的 Harness2 研究在模型权重固定时递归改进执行 harness 与持久改进 harness。基准提升为项目报告，未独立复现；部分 executor 配置会关闭 sandbox。"
key_points:
- "组件包括 system prompt、guardrails、memory、工具指引、subagents、skills、scripts 和 plugins。"
- "运行环境要求 Linux、Python 3.12 和 uv；模型评测还需云端配置并可能产生成本。"
- "执行器的网络与沙箱设置需先审查；本机未运行。"
repositories:
- https://github.com/google-research/harness2
archive_manifests:
- storage/repositories/google-research/harness2/versions/1cfe254e8d25b15f37048c3730134686abe60335/manifest.json
discovery_urls:
- https://github.com/google-research/harness2
---

# Harness2

## 项目要点

Harness2 是给 OpenCode、Codex 等编码 Agent 使用的配置与评测项目，把 system prompt、权限护栏、记忆、工具规则、子 Agent、Skills、脚本和插件整理成可复用设置。用户按目标 Agent 安装或引用配置，也可运行基准观察任务表现；它调整的是 Agent 的工作方式，不提供新的基础模型。

组件包括 system prompt、guardrails、memory、工具指引、subagents、skills、scripts 和 plugins，涉及 OpenCode/Codex 与多个 Agent 基准。文档给出 Linux、Python 3.12、uv 等要求；模型评测可能需要 Node.js、Google Cloud CLI、Vertex AI、Docker/Pandoc/Poppler 并产生 API 成本。README 自报最高 11.5 分基准提升，未独立复现。

## 判断

项目把模型以外的提示、记忆、工具和工作流视为可优化对象。报告结果依赖基准、评估器与具体模型；README 也提示 rubric leakage 风险。

## 限制

未运行基准或云端工作流。项目提醒部分 executor 网络不受限且 Codex sandbox 关闭，复现前须审查隔离和权限。

## 来源

- Repository: https://github.com/google-research/harness2
- Inbox record: llm/2026-10-19-062737.md
- Captured commit: 1cfe254e8d25b15f37048c3730134686abe60335
- README: https://github.com/google-research/harness2/blob/1cfe254e8d25b15f37048c3730134686abe60335/README.md
- Paper: https://arxiv.org/abs/2610.14224
- Archive manifest: storage/repositories/google-research/harness2/versions/1cfe254e8d25b15f37048c3730134686abe60335/manifest.json
- Checked: 2026-10-19; complete

## Knowledge Graph

```knowledge-graph
{
  "nodes":[
    {"id":"project:google-research/harness2","label":"Harness2","type":"project"},
    {"id":"concept:agent-harness","label":"Agent harness","type":"concept"},
    {"id":"concept:agent-evaluation","label":"Agent 评测","type":"concept"}
  ],
  "edges":[
    {"source":"project:google-research/harness2","target":"concept:agent-harness","relation":"研究递归改进 Agent harness","status":"source_claim","evidence":"https://github.com/google-research/harness2/blob/1cfe254e8d25b15f37048c3730134686abe60335/README.md"},
    {"source":"project:google-research/harness2","target":"concept:agent-evaluation","relation":"使用多个 benchmark 报告评测结果","status":"source_claim","evidence":"https://github.com/google-research/harness2/blob/1cfe254e8d25b15f37048c3730134686abe60335/README.md"}
  ]
}
```
