---
type: github
status: processed
created: 2026-10-10
record_kind: knowledge_card
card_id: openmontage
subcategory: AI 视频与动画制作
graph_include: true
summary: OpenMontage 将 AI 编程助手接入分阶段视频制作流程，覆盖研究、脚本、素材、剪辑与合成；仓库自述包含 12 条流水线，未本机运行验证。
key_points:
- 当前固定版本 README 描述参考视频分析、图像与真实视频素材、Remotion 合成及人工确认创作决策。
- 仓库自述包含 12 条流水线、100 余种工具和 700 余项 Agent Skills；数量未独立盘点。
- 代码采用 AGPL-3.0。当前 commit 为浅快照；此前归档保留了旧 commit 的完整历史。
repositories:
- https://github.com/OpenMontageInc/OpenMontage
- https://github.com/openmontageinc/openmontage
archive_manifests:
- storage/repositories/calesthio/openmontage/versions/c8066452325cb57c8fc1ba8c2a71b6e8842e6b65/manifest.json
- storage/repositories/openmontageinc/openmontage/versions/fecb9a1e3cc23ef84de30b272059457a427f16f8/manifest.json
discovery_urls:
- https://github.com/calesthio/OpenMontage
- https://github.com/OpenMontageInc/OpenMontage
---

# OpenMontage：Agent 编排的视频制作

## 项目要点

OpenMontage 将支持读取文件和运行代码的 AI 编程助手用于视频制作。固定版本 README 描述从参考视频分析、研究和脚本，到生成图像或检索真实动态素材、剪辑时间线与 Remotion 合成的流程；项目还提供多种制作流水线和 Agent Skills。仓库自述包含 12 条流水线、100 余种工具和 700 余项技能与制作知识文件，数量未独立盘点。[当前固定版本 README](https://github.com/OpenMontageInc/OpenMontage/blob/fecb9a1e3cc23ef84de30b272059457a427f16f8/README_zh-CN.md)

README 列出的运行条件包括 Python 3.10+、FFmpeg、Node.js 和 AI 编程助手。项目在创作过程中设置人工确认。仓库许可为 AGPL-3.0。

此前记录的 Backlot 看板、阶段状态恢复与交付检查对应旧归档版本；当前版本仍需结合固定 commit 的具体文档核对。旧仓库地址 `calesthio/OpenMontage` 当前重定向至 `OpenMontageInc/OpenMontage`，两次采集沿用同一张项目卡。

## 限制

本机未安装或运行，工作流、provider 兼容性和产出质量未独立验证。当前 commit `fecb9a1e3cc23ef84de30b272059457a427f16f8` 按浅快照归档，不含 Git 历史；清单未列出子模块或保留的 LFS 对象。较早的 commit `c8066452325cb57c8fc1ba8c2a71b6e8842e6b65` 另有完整历史归档。

## 来源

- Repository: https://github.com/OpenMontageInc/OpenMontage
- Earlier repository URL: https://github.com/calesthio/OpenMontage
- Capture records: `tools/2026-10-10-015800-github-calesthio-openmontage.md`; `tools/2026-10-19-120914.md`; `tools/2026-11-14-220529.md`
- Current commit: `fecb9a1e3cc23ef84de30b272059457a427f16f8`
- Earlier archived commit: `c8066452325cb57c8fc1ba8c2a71b6e8842e6b65`
- Current archive manifest: `storage/repositories/openmontageinc/openmontage/versions/fecb9a1e3cc23ef84de30b272059457a427f16f8/manifest.json`
- Earlier archive manifest: `storage/repositories/calesthio/openmontage/versions/c8066452325cb57c8fc1ba8c2a71b6e8842e6b65/manifest.json`
- Checked: 2026-11-15

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:openmontage", "label": "OpenMontage", "type": "project"},
    {"id": "concept:agentic-video-production", "label": "Agent 视频制作", "type": "concept"},
    {"id": "tool:remotion", "label": "Remotion", "type": "tool"},
    {"id": "workflow:human-approval-gates", "label": "人工确认节点", "type": "workflow"}
  ],
  "edges": [
    {"source": "project:openmontage", "target": "concept:agentic-video-production", "relation": "提供编排式视频制作工作流", "status": "source_claim", "evidence": "https://github.com/OpenMontageInc/OpenMontage/blob/fecb9a1e3cc23ef84de30b272059457a427f16f8/README_zh-CN.md"},
    {"source": "project:openmontage", "target": "tool:remotion", "relation": "使用其进行视频合成", "status": "source_claim", "evidence": "https://github.com/OpenMontageInc/OpenMontage/blob/fecb9a1e3cc23ef84de30b272059457a427f16f8/README_zh-CN.md"},
    {"source": "project:openmontage", "target": "workflow:human-approval-gates", "relation": "项目流程描述包含创作决策确认", "status": "source_claim", "evidence": "https://github.com/OpenMontageInc/OpenMontage/blob/fecb9a1e3cc23ef84de30b272059457a427f16f8/README_zh-CN.md"}
  ]
}
```
