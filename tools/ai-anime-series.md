---
type: github
status: processed
created: 2026-11-05
record_kind: knowledge_card
card_id: ai-anime-series
subcategory: AI 视频与动画制作
graph_include: true
summary: ai-anime-series 提供以 Claude Skill、即梦画布和 Seedance 2.5 协作制作 AI 动画连续剧的流程与辅助脚本。
key_points:
- 流程依赖即梦会员及 Seedance 服务，并需要 Python 3.9、ffmpeg 与 Pillow；本次未生成或剪辑成片。
- 许可分层：scripts/ 为 MIT，文档、示例、模板、素材、SKILL.md 和 README 为 CC BY-NC 4.0。
- 项目记录的是一套制作工作流，生成效果与服务权限依赖外部平台。
repositories:
- https://github.com/10291124jcjc-dotcom/ai-anime-series
archive_manifests:
- storage/repositories/10291124jcjc-dotcom/ai-anime-series/versions/b750b5a8f8c7a8d5bc8ed47de22f6e84fa99fe6b/manifest.json
discovery_urls:
- https://github.com/10291124jcjc-dotcom/ai-anime-series
---

# AI Anime Series：连续剧制作工作流

## 项目要点

固定版本 README 描述一套通过 Claude Skill 配合即梦画布与 Seedance 2.5 制作 AI 动画连续剧的工作流，包含剧情与分镜、镜头提示词整理、素材组织及后续剪辑脚本。仓库以实际制作流程和辅助脚本为主，不提供可以直接视为成片质量证明的模型评测。

## 环境与限制

README 要求即梦会员及可用的 Seedance 服务，并列出 Python 3.9、ffmpeg 和 Pillow。生成能力、排队情况、可用额度和地区可用性由外部平台决定；本次未调用这些服务或生成视频。

## 许可

固定版本 LICENSE 将许可分为两部分：`scripts/` 目录代码采用 MIT；`docs/`、`examples/`、`templates/`、`assets/`、`SKILL.md` 与 `README.md` 采用 CC BY-NC 4.0。复用不同目录内容前应按对应许可处理。

## 来源

- Repository: https://github.com/10291124jcjc-dotcom/ai-anime-series
- Discovery URL: https://github.com/10291124jcjc-dotcom/ai-anime-series
- Capture record: `tools/2026-11-05-011529.md`
- Archived code: `storage/repositories/10291124jcjc-dotcom/ai-anime-series/mirror.git`
- Commit: `b750b5a8f8c7a8d5bc8ed47de22f6e84fa99fe6b`
- README: https://github.com/10291124jcjc-dotcom/ai-anime-series/blob/b750b5a8f8c7a8d5bc8ed47de22f6e84fa99fe6b/README.md
- License: https://github.com/10291124jcjc-dotcom/ai-anime-series/blob/b750b5a8f8c7a8d5bc8ed47de22f6e84fa99fe6b/LICENSE
- Archive manifest: `storage/repositories/10291124jcjc-dotcom/ai-anime-series/versions/b750b5a8f8c7a8d5bc8ed47de22f6e84fa99fe6b/manifest.json`
- Checked: 2026-11-05; manifest reports a complete fixed-commit archive.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:10291124jcjc-dotcom/ai-anime-series","label":"AI Anime Series","type":"project"},{"id":"workflow:ai-anime-production","label":"AI 动画连续剧制作流程","type":"workflow"},{"id":"service:seedance-2.5","label":"Seedance 2.5","type":"service"}],"edges":[{"source":"project:10291124jcjc-dotcom/ai-anime-series","target":"workflow:ai-anime-production","relation":"README 描述结合 Claude Skill、即梦画布与辅助脚本制作连续剧的流程","status":"source_claim","evidence":"https://github.com/10291124jcjc-dotcom/ai-anime-series/blob/b750b5a8f8c7a8d5bc8ed47de22f6e84fa99fe6b/README.md"},{"source":"project:10291124jcjc-dotcom/ai-anime-series","target":"service:seedance-2.5","relation":"README 将 Seedance 2.5 作为生成视频的外部服务","status":"source_claim","evidence":"https://github.com/10291124jcjc-dotcom/ai-anime-series/blob/b750b5a8f8c7a8d5bc8ed47de22f6e84fa99fe6b/README.md"}]}
```
