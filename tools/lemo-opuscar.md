---
type: github
status: processed
created: 2026-10-25
record_kind: knowledge_card
card_id: lemo-opuscar
subcategory: AI 视频与动画制作
graph_include: true
summary: Claude 插件与代码风格库，可由 coding agent 按 59 种短片风格或用户定制风格生成逐帧动画视频。
key_points:
- README 自述画面以 Canvas/WebGL 逐帧代码渲染，使用 TTS 和采样库音乐；项目称不依赖视频生成或素材库画面。
- 项目标注为 Claude 优先并针对 Opus 5.5 调整；其他模型表现未保证。
- README 将代码/文档标为 MIT、样片与静帧标为 CC BY 4.0，并指出三段配音不在 CC BY 范围内。
repositories:
- https://github.com/lemomo-ai/lemo-opuscar
archive_manifests:
- storage/repositories/lemomo-ai/lemo-opuscar/versions/413a6bd6d78ebd3bdd5abaec9538a26867f890df/manifest.json
discovery_urls:
- https://github.com/lemomo-ai/lemo-opuscar
---

# Lemo-Opuscar：代码生成短片风格工具箱

## Overview

固定版本 README 将 Lemo-Opuscar 描述为一套短片风格库和 Claude 插件：用户选择库中风格或定制风格，coding agent 根据主题生成短片。README 自述其画面使用 Canvas/WebGL 逐帧绘制，配以 TTS 旁白和音乐，不使用视频生成模型或素材库画面。

## Category

通用软件 / AI 视频与动画制作工具

## Source

- Repository: https://github.com/lemomo-ai/lemo-opuscar
- Discovery URLs:
  - https://github.com/lemomo-ai/lemo-opuscar
  - https://github.com/lemomo-ai/lemo-opuscar
- Capture records:
  - tools/2026-10-25-225433.md
  - tools/2026-10-25-231856.md
- Archived code: storage/repositories/lemomo-ai/lemo-opuscar/mirror.git
- Captured commit: 413a6bd6d78ebd3bdd5abaec9538a26867f890df
- README: https://github.com/lemomo-ai/lemo-opuscar/blob/413a6bd6d78ebd3bdd5abaec9538a26867f890df/README.zh-CN.md
- Archive manifest: storage/repositories/lemomo-ai/lemo-opuscar/versions/413a6bd6d78ebd3bdd5abaec9538a26867f890df/manifest.json
- Checked: 2026-10-28; 固定 commit、英文和中文 README 已保存；manifest 标记 complete，无子模块；仅保留 depth=1 浅快照，不含 Git 历史
- Access: 固定版本的源码树和文档已归档；未安装插件或生成影片

## Repository Description

中文 README 自述风格库包含 59 种影片风格，覆盖 2D、2.5D 和 3D 示例；用户可以选用、修改或从空白建立自己的风格。Claude 插件流程让 Agent 先读取导演、技术和风格指南，再按主题、素材、分镜偏好生成和自检影片。

README 给出的依赖包括 Node.js 20 及以上、ffmpeg、Python 3.11 及以上或 uv。它称单支影片生成通常需要 30–60 分钟并使用较多 token。项目明确称主要面向 Claude、按 Claude Opus 5.5 调整，其他模型未保证相同复现效果。

## Verified Facts

- 固定 commit 为 413a6bd6d78ebd3bdd5abaec9538a26867f890df；manifest 标记代码归档 complete，镜像约 82.96 MB，保留该 commit 的浅快照，没有下载历史。
- README 将代码和文档标为 MIT，将样片和静帧标为 CC BY 4.0；还指出 Game Show Flat、Paper-cut Lightbox 和 Broadcast News Package 中的三段配音不在该 CC BY 授权范围内。
- README 描述该工具使用代码逐帧绘制而非生成式视频，但此说法没有通过运行或审阅全部实现独立验证。

## Analysis

该仓库把风格示例、分镜指南和程序化绘制工具组合成由 coding agent 驱动的视频制作流程。与调用视频生成模型相比，它强调代码可控的画面风格；但制作耗时、模型适配和成片质量仍需结合具体机器与 Agent 实际验证。

## Unknowns and Limits

- 未安装 Claude 插件、检查运行依赖或生成短片。
- 未验证 README 所列的 59 种风格、输出画质、渲染时间或跨模型效果。
- 样片授权有明确例外；复用音轨、TTS 或素材前须核对固定版本许可和对应资产来源。
- 本归档只保留最新固定 commit 的浅快照，不含仓库历史；manifest 标记代码树归档 complete。

## Relation To My Research

- 与 tools/ai-video-production-skills-saas-workflow.md 的代码生成视频和 Agent 技能方向相关；本项目提供的是风格库与 Claude 插件流程。

## Research Value and Risks

中高参考价值：适合研究 Agent 驱动的程序化动画、分镜和风格复用。部署前应核对 Claude 模型适配和运行成本；制作商业素材时要区分 MIT 代码、CC BY 样片和不在 CC BY 范围内的配音。

## Next Action

- [ ] 如需试用，先检查固定 commit 的安装说明和声轨许可，再在独立目录生成一个短片并确认素材来源。

## Knowledge Graph

~~~knowledge-graph
{
  "nodes": [
    {"id": "project:lemomo-ai/lemo-opuscar", "label": "Lemo-Opuscar", "type": "project"},
    {"id": "concept:code-generated-video", "label": "代码逐帧生成视频", "type": "video_workflow"},
    {"id": "skill:lemo-opuscar", "label": "lemo-opuscar Claude 插件", "type": "agent_skill"},
    {"id": "library:film-styles", "label": "短片风格库", "type": "style_library"}
  ],
  "edges": [
    {"source": "project:lemomo-ai/lemo-opuscar", "target": "concept:code-generated-video", "relation": "README 自述使用代码逐帧绘制", "status": "source_claim", "evidence": "https://github.com/lemomo-ai/lemo-opuscar/blob/413a6bd6d78ebd3bdd5abaec9538a26867f890df/README.zh-CN.md"},
    {"source": "project:lemomo-ai/lemo-opuscar", "target": "skill:lemo-opuscar", "relation": "README 提供 Claude 插件与 Agent skill", "status": "source_claim", "evidence": "https://github.com/lemomo-ai/lemo-opuscar/blob/413a6bd6d78ebd3bdd5abaec9538a26867f890df/README.zh-CN.md"},
    {"source": "skill:lemo-opuscar", "target": "library:film-styles", "relation": "README 说明插件调用风格库生成影片", "status": "source_claim", "evidence": "https://github.com/lemomo-ai/lemo-opuscar/blob/413a6bd6d78ebd3bdd5abaec9538a26867f890df/README.zh-CN.md"}
  ]
}
~~~
