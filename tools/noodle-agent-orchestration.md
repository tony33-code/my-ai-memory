---
type: github
status: processed
created: 2026-12-31
record_kind: knowledge_card
card_id: noodle-agent-orchestration
subcategory: Agent 编排
graph_include: true
summary: Noodle 用 Markdown 技能定义调度和执行流程，通过独立 Git 工作树运行并合并 Agent 任务。
key_points:
- 支持 Claude 和 Codex 路由，调度技能通过 schedule 字段描述触发条件。
- 自动、监督和手动三种模式控制调度、派发与合并的人工参与程度。
- 项目可用脚本适配外部待办系统，默认使用 Markdown 待办。
repositories:
- https://github.com/poteto/noodle
archive_manifests:
- storage/repositories/poteto/noodle/versions/82d2921c52370f23f29086de81ccfb600939c037/manifest.json
discovery_urls:
- https://github.com/poteto/noodle
---

# Noodle：基于技能的 Agent 编排

## 项目要点

Noodle 是 Go 编写的 Agent 编排工具。项目文档描述的循环先读取项目状态，由调度 Agent 写入订单，再按订单派发加载相应技能的执行 Agent。执行在独立工作树中进行，完成后进入合并流程。

技能默认从 `.agents/skills/` 发现。带有 `schedule:` frontmatter 的技能由调度 Agent 根据自然语言条件决定何时运行。示例展示了从待办生成订单，再依次执行、测试和部署的流程。

项目配置支持 Claude 和 Codex 路由。文档将运行模式分为 auto、supervised、manual，分别允许自动合并、人工批准合并、人工触发各阶段。外部待办可通过项目根目录下执行的脚本适配，sync 输出逐行 JSON。

## 限制

调度条件由 Agent 解读，涉及确定性触发的任务需要额外检查实际调度结果。示例依赖 tmux 和 Claude Code 或 Codex CLI。本轮核对固定版本文档和源码结构，未安装或运行编排流程。

## 来源

- Repository: https://github.com/poteto/noodle
- Fixed installation guide: https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/INSTALL.md
- Skills: https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/docs/concepts/skills.md
- Modes: https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/docs/concepts/modes.md
- Adapters: https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/docs/concepts/adapters.md
- License: https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/LICENSE
- Capture record: tools/2026-12-30-141936.md
- Archived code: storage/repositories/poteto/noodle/
- Commit: 82d2921c52370f23f29086de81ccfb600939c037
- Archive: 1,367 tree entries, no submodules or LFS pointers; connectivity verified. MIT license.
- Checked: 2026-12-31

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id":"project:poteto/noodle","label":"Noodle","type":"project"},
    {"id":"concept:noodle-scheduled-skill","label":"Noodle 调度技能","type":"concept"},
    {"id":"concept:noodle-worktree","label":"Noodle 独立工作树","type":"concept"},
    {"id":"concept:noodle-backlog-adapter","label":"Noodle 待办适配器","type":"component"},
    {"id":"agent:codex","label":"Codex","type":"agent"}
  ],
  "edges": [
    {"source":"project:poteto/noodle","target":"concept:noodle-scheduled-skill","relation":"通过 schedule 字段发现可自主调度的技能","status":"source_claim","evidence":"https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/docs/concepts/skills.md"},
    {"source":"project:poteto/noodle","target":"concept:noodle-worktree","relation":"在独立工作树运行执行任务并合并结果","status":"source_claim","evidence":"https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/INSTALL.md"},
    {"source":"project:poteto/noodle","target":"concept:noodle-backlog-adapter","relation":"通过脚本同步外部待办","status":"source_claim","evidence":"https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/docs/concepts/adapters.md"},
    {"source":"project:poteto/noodle","target":"agent:codex","relation":"提供 Codex 路由配置","status":"source_claim","evidence":"https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/INSTALL.md"}
  ]
}
```
