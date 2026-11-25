---
type: github
status: processed
created: 2026-11-25
record_kind: knowledge_card
card_id: cli-anything
subcategory: Agent 工具
graph_include: true
summary: CLI-Anything 让编码 Agent 按七阶段流程基于软件源码生成可安装的专用 CLI harness，并以真实软件作为后端。
key_points:
- 生成的 Click CLI 提供交互 REPL 和 JSON 输出，流程包含分析、设计、实现、测试、文档及安装。
- CLI-Hub 是配套的独立发现与安装工具，用于管理现有社区 harness 和第三方 CLI。
- README 指出生成质量依赖强模型和可用源码；首次生成可能需人工修正或多轮 refine。
repositories:
- https://github.com/HKUDS/CLI-Anything
- https://github.com/hkuds/cli-anything
archive_manifests:
- storage/repositories/hkuds/cli-anything/versions/34f519533bc175d2fe287ab8316b0dd99bb9cc43/manifest.json
discovery_urls:
- https://github.com/HKUDS/CLI-Anything
---

# CLI-Anything

## 项目要点

固定版本 README 将仓库分成两类能力：面向 Claude Code、Cursor、Pi、Codex 等编码 Agent 的生成插件/Skill，以及目标软件的专用 CLI harness。生成流程按七阶段工作：分析源码与 GUI/API、设计命令和状态模型、实现 Click 命令、规划并编写测试、更新文档、打包安装。目标软件实际负责生成、渲染或编辑文件；CLI 提供结构化控制层，不取代应用本身。

CLI-Hub 是单独的 Python 包管理器，可搜索、安装、更新和卸载现有 harness 及部分第三方 CLI。它与从软件源码生成新 harness 的插件流程不同。仓库中的 Codex Skill 也有独立安装说明。

## 限制

- README 指出，可靠生成依赖较强的基础模型；较弱模型可能生成不完整或有误的命令。目标软件需有可分析的源代码，单次生成也不一定覆盖全部能力，可能需要多轮 refine 和人工修正。
- 测试计划包含单元测试和真实软件后端的端到端检查。README 汇总的测试数量属于项目报告；本轮未安装插件、生成 CLI 或运行其测试。
- 固定版本 `LICENSE` 为 Apache License 2.0。

## 相关类别

主类放在 `llm/`，因为核心贡献是为编码 Agent 构建软件操作接口；关联类别为 `tools/`，生成目标和后端是具体桌面及专业软件。

## 来源

- Repository: https://github.com/HKUDS/CLI-Anything
- Discovery URL: https://github.com/HKUDS/CLI-Anything
- Capture record: `llm/2026-11-24-232942.md`
- Archived code: `storage/repositories/hkuds/cli-anything/`
- Commit: `34f519533bc175d2fe287ab8316b0dd99bb9cc43`
- README: https://github.com/HKUDS/CLI-Anything/blob/34f519533bc175d2fe287ab8316b0dd99bb9cc43/README.md
- 中文说明: https://github.com/HKUDS/CLI-Anything/blob/34f519533bc175d2fe287ab8316b0dd99bb9cc43/README_CN.md
- License: https://github.com/HKUDS/CLI-Anything/blob/34f519533bc175d2fe287ab8316b0dd99bb9cc43/LICENSE
- Checked: 2026-11-25
- Archive: complete, 1,872 paths; no submodules or LFS pointers.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:HKUDS/CLI-Anything", "label": "CLI-Anything", "type": "project"},
    {"id": "concept:agent-cli-harness", "label": "Agent 可用 CLI harness", "type": "concept"},
    {"id": "tool:cli-hub", "label": "CLI-Hub", "type": "tool"}
  ],
  "edges": [
    {"source": "project:HKUDS/CLI-Anything", "target": "concept:agent-cli-harness", "relation": "按七阶段流程从软件源码生成命令行 harness", "status": "source_claim", "evidence": "https://github.com/HKUDS/CLI-Anything/blob/34f519533bc175d2fe287ab8316b0dd99bb9cc43/README.md"},
    {"source": "project:HKUDS/CLI-Anything", "target": "tool:cli-hub", "relation": "提供 CLI-Hub 作为发现和安装配套", "status": "source_claim", "evidence": "https://github.com/HKUDS/CLI-Anything/blob/34f519533bc175d2fe287ab8316b0dd99bb9cc43/README.md"}
  ]
}
```
