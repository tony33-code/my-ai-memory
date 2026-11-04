---
type: github
status: processed
created: 2026-11-05
record_kind: knowledge_card
card_id: vibe-knowledge
subcategory: AI 视频与动画制作
graph_include: true
summary: vibe-knowledge 是 Claude Code 技能，可把带来源的研究内容转成配音、代码渲染并经 QA 的知识视频。
key_points:
- README 报告支持 1080p60 输出和 44 种视觉风格；这些能力未由本次运行验证。
- 流程含引用覆盖检查和人工检查点；增强生成会消耗 Renoise 模型额度。
- 需要 Claude Code、Python、ffmpeg 与语音配置，MIT 许可。
repositories:
- https://github.com/andyhuo520/vibe-knowledge
archive_manifests:
- storage/repositories/andyhuo520/vibe-knowledge/versions/c3a13a85f7cc560e5d396f063baecea4b2748e1e/manifest.json
discovery_urls:
- https://github.com/andyhuo520/vibe-knowledge
---

# Vibe Knowledge：来源可追溯的知识视频制作

## 项目要点

固定版本 README 描述一个 Claude Code 技能工作流，按研究、脚本、配音、代码渲染、质量检查与发布组织知识视频制作。项目称可输出 1080p60 视频，并提供 44 种视觉风格；流程包含事实引用覆盖率检查和人工确认节点，目标是让事实与来源保持对应。

## 运行与额度

README 列出 Claude Code、Python 依赖和 ffmpeg；语音可用随附声音或接入 MiMo 凭据。基础模式标记为不使用 Renoise 额度，增强生成会调用 Renoise 模型并消耗相应额度。这里不记录具体价格，因额度规则可能随服务变化。

## 限制

风格数量、视频规格和流程能力为项目文档声明，未由本次实际渲染验证。语音配置、模型服务和人工审核仍是完整产出的组成部分；代码归档不等于生成视频通过质量审查。

## 许可

仓库声明 MIT 许可。

## 来源

- Repository: https://github.com/andyhuo520/vibe-knowledge
- Discovery URL: https://github.com/andyhuo520/vibe-knowledge
- Capture record: `tools/2026-11-04-014450.md`
- Archived code: `storage/repositories/andyhuo520/vibe-knowledge/mirror.git`
- Commit: `c3a13a85f7cc560e5d396f063baecea4b2748e1e`
- README: https://github.com/andyhuo520/vibe-knowledge/blob/c3a13a85f7cc560e5d396f063baecea4b2748e1e/README.md
- Archive manifest: `storage/repositories/andyhuo520/vibe-knowledge/versions/c3a13a85f7cc560e5d396f063baecea4b2748e1e/manifest.json`
- Checked: 2026-11-05; manifest reports a complete fixed-commit archive.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:andyhuo520/vibe-knowledge","label":"Vibe Knowledge","type":"project"},{"id":"workflow:source-cited-knowledge-video","label":"带来源的知识视频流程","type":"workflow"},{"id":"capability:citation-coverage-check","label":"引用覆盖检查","type":"capability"}],"edges":[{"source":"project:andyhuo520/vibe-knowledge","target":"workflow:source-cited-knowledge-video","relation":"README 描述研究到配音、渲染、QA 和发布的视频工作流","status":"source_claim","evidence":"https://github.com/andyhuo520/vibe-knowledge/blob/c3a13a85f7cc560e5d396f063baecea4b2748e1e/README.md"},{"source":"project:andyhuo520/vibe-knowledge","target":"capability:citation-coverage-check","relation":"README 描述为视频事实检查引用覆盖并包含人工审核步骤","status":"source_claim","evidence":"https://github.com/andyhuo520/vibe-knowledge/blob/c3a13a85f7cc560e5d396f063baecea4b2748e1e/README.md"}]}
```
