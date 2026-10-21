---
type: github
status: processed
created: 2026-10-02
record_kind: knowledge_card
card_id: hypit
subcategory: AI 视频与动画制作
graph_include: true
summary: Hypit 为 Claude Code、Codex 等编码 Agent 提供视频工作流语言和工具，可从参考视频、模板或文字描述构建可编辑工作流。README
  的示例、速度和成本为项目自述；源码已完整归档，未在本机运行。
key_points:
- 工作流覆盖画面、字幕、B-roll 与特效，并以词级时间对齐组织内容。
- README 给出 Skills 安装入口；首次使用时由 Agent 检查并准备 Hypit 可执行程序。
- Hypit 的修改版 Apache 2.0 许可证限制商业转售与多租户托管服务。
repositories:
- https://github.com/hypit-ai/hypit
archive_manifests:
- storage/repositories/hypit-ai/hypit/versions/0d36de9a9d17562fca0e478969b80eb1c16a7693/manifest.json
discovery_urls:
- https://github.com/hypit-ai/hypit
---

# Hypit：面向 Agent 的可复用视频制作工作流

## Overview

固定版本 README 描述 Hypit 为 Claude Code、Codex 等编码 Agent 提供视频创作语言和系统。它可以从参考视频提取制作 workflow，也可从模板或文字描述创建；内容包含画面、字幕、B-roll 和特效，以词级时间组织。README 展示 SVML 源文件与实时预览，并将可编辑、可重跑的 workflow 作为产物。

## Category

AI 视频与动画制作 / Agent 工具

## Source

- Repository: https://github.com/hypit-ai/hypit
- Original capture: `tools/2026-10-02-223700-github-hypit-ai-hypit.md`
- Additional capture and archive request: `tools/2026-10-20-170820-github-hypit.md`
- Captured commit: 0d36de9a9d17562fca0e478969b80eb1c16a7693
- README: https://github.com/hypit-ai/hypit/blob/0d36de9a9d17562fca0e478969b80eb1c16a7693/README.zh-CN.md
- Archived code mirror: `storage/repositories/hypit-ai/hypit/mirror.git`
- Archive manifest: `storage/repositories/hypit-ai/hypit/versions/0d36de9a9d17562fca0e478969b80eb1c16a7693/manifest.json`
- License: https://github.com/hypit-ai/hypit/blob/0d36de9a9d17562fca0e478969b80eb1c16a7693/LICENSE
- Checked: 2026-10-20; complete mirror, 113 README files, no warnings or submodules

## Repository Description

README 自述，Hypit 的核心能力是复刻短视频结构并替换素材，也支持从描述从零创建视频 workflow。示例覆盖 UGC、播客和街头采访。README 给出的 Skills 安装命令是 `npx skills add hypit-ai/hypit -g`；首次使用时 Agent 检查并协助准备可执行程序。64 路 Chromium 并发渲染和约 1 美元单条示例成本都是项目自述，未独立复现。

## Verified Facts

- 固定 commit 包含英文/中文 README、许可证及源码；归档 manifest 标记 complete，warnings 为空，无 Git 子模块。
- 根 `package.json` 声明 Node.js >=22.15.0，并采用 TypeScript/pnpm workspace。
- LICENSE 是修改版 Apache 2.0，附加条件允许组织内部使用；未经书面授权，不得用作面向多个外部 workspace 的托管服务，或为商业收益向第三方销售、许可和提供 Hypit/衍生作品。
- README 表示创作者拥有生成视频和其他产出；第三方模型与服务可能另有条款。

## Analysis

Hypit 把视频制作组织为可编辑、可重跑的 Agent 工作流，适合评估素材替换、字幕和特效编排。商业托管或转售有额外许可条件，应在部署前按完整 LICENSE 核对授权。

## Unknowns and Limits

- 本机未安装或运行；README 的渲染性能、成片质量与成本示例尚未独立验证。
- 生成模型、视频处理和第三方托管服务可能需要单独账号、凭据和费用。

## Relation To My Research

- 可与 [OpenMontage](openmontage.md) 及 [华数 Art Motion](huashu-art-motion.md) 对照，研究 Agent 视频流程、生成式动画与可复用编辑 workflow。

## Research Value and Risks

可作为 Agent 驱动的视频创作与工作流编排工具参考。商用前需审阅修改版 Apache 许可证和第三方服务条款。

## Next Action

- [ ] 如需试用，先检查运行环境、模型/API 费用和 Hypit 可执行程序来源；商业部署前确认许可证授权。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:hypit-ai/hypit", "label": "Hypit", "type": "project"},
    {"id": "concept:agentic-video-workflow", "label": "Agent 视频工作流", "type": "concept"},
    {"id": "concept:svml", "label": "SVML 视频工作流语言", "type": "concept"},
    {"id": "concept:video-generation", "label": "视频生成与渲染", "type": "concept"}
  ],
  "edges": [
    {"source": "project:hypit-ai/hypit", "target": "concept:agentic-video-workflow", "relation": "为编码 Agent 提供可编辑和可重跑的视频创作 workflow", "status": "source_claim", "evidence": "https://github.com/hypit-ai/hypit/blob/0d36de9a9d17562fca0e478969b80eb1c16a7693/README.zh-CN.md"},
    {"source": "project:hypit-ai/hypit", "target": "concept:svml", "relation": "README 展示 SVML 源文件和实时视频预览", "status": "source_claim", "evidence": "https://github.com/hypit-ai/hypit/blob/0d36de9a9d17562fca0e478969b80eb1c16a7693/README.zh-CN.md"},
    {"source": "project:hypit-ai/hypit", "target": "concept:video-generation", "relation": "可编排素材生成、字幕、特效和代码渲染", "status": "source_claim", "evidence": "https://github.com/hypit-ai/hypit/blob/0d36de9a9d17562fca0e478969b80eb1c16a7693/README.zh-CN.md"}
  ]
}
```
