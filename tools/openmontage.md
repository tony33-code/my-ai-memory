---
type: github
status: processed
created: 2026-10-10
record_kind: knowledge_card
card_id: openmontage
subcategory: AI 视频与动画制作
graph_include: true
summary: "OpenMontage 为 AI coding assistant 提供多阶段视频制作流程和工具，创作决策处保留人工审阅；许可证为 AGPLv3，本机未安装或运行。"
key_points:
- "仓库自报包含 10 多种 pipeline、100 多个工具及 700 多个知识与技能文件，数量未独立盘点。"
- "流程覆盖研究、脚本、旁白、素材、字幕和视频制作，并在关键创作决策处等待人工审批。"
- "其他分支和标签不在当前资料范围内；依赖和可选媒体服务需按项目文档核对。"
repositories:
- https://github.com/calesthio/OpenMontage
- https://github.com/calesthio/openmontage
archive_manifests:
- storage/repositories/calesthio/openmontage/versions/c8066452325cb57c8fc1ba8c2a71b6e8842e6b65/manifest.json
discovery_urls:
- https://github.com/calesthio/OpenMontage
---

# OpenMontage：由 Agent 编排的视频生产系统

## 项目要点

OpenMontage 是由 Agent 编排的视频生产系统，把研究、脚本、旁白、素材、字幕和剪辑拆成多个有状态阶段，并在创作决策处安排人工确认。用户提交视频目标后，Agent 按 pipeline 逐步生成和整理素材，Backlot 看板跟踪进度、恢复状态并检查交付；它生成的是可审核的视频项目与文件，不是完全无人参与的一键成片器。

项目以流程清单和阶段技能组织研究、脚本、旁白、素材、字幕和视频制作，并在创作决策处保留人工确认；还包含 Backlot 看板、状态恢复和交付前检查。仓库称有 10 多种 pipeline、100 多个工具及 700 多个知识/技能文件，数量未逐项盘点。安装要求和可选 provider 见[项目文档](https://github.com/calesthio/OpenMontage/blob/c8066452325cb57c8fc1ba8c2a71b6e8842e6b65/README.md)为准。归档的 LICENSE 文件标注 GNU AGPLv3。

## 核实结果

- 该 commit 的仓库树没有 Git submodule，也没有 Git LFS 指针文件。
- 仓库 LICENSE 文件为 GNU Affero General Public License v3.0。
- README 提到 Python 3.10+、Node.js 18+ 和 FFmpeg；HyperFrames 相关部分要求 Node.js 22。实际安装前应以固定 README 为准。
- 本机未安装依赖或运行 pipeline，不能据此确认执行成功、服务可用性或成片质量。

## 判断

该仓库可作为多阶段媒体生产编排、可恢复状态和人工审阅节点的工程参考。README 展示的是项目设计意图和自述能力；没有本地运行证据，工具覆盖范围、第三方 provider 兼容性及输出质量仍待验证。AGPLv3 对再分发和改动版本有相应义务，采用前应结合具体使用方式审查许可证。

## 限制

- 其他远端分支和标签未归档；本归档只覆盖 main 分支及其 480 个提交历史。
- 项目的 pipeline、工具和文件数量未经独立统计。
- 未安装或运行项目；所需 API/provider、媒体依赖和实际输出尚未验证。


## 相关项目

可与其他 AI 视频和动画制作工具比较其 Agent 编排、阶段化技能、人工确认及断点续作设计。

## 来源

- Repository: https://github.com/calesthio/OpenMontage
- Discovery URL: https://github.com/calesthio/OpenMontage
- Inbox record: tools/2026-10-19-120914.md
- Earlier capture: tools/2026-10-10-015800-github-calesthio-openmontage.md
- Captured commit: c8066452325cb57c8fc1ba8c2a71b6e8842e6b65
- README: https://github.com/calesthio/OpenMontage/blob/c8066452325cb57c8fc1ba8c2a71b6e8842e6b65/README.md
- Archive manifest: storage/repositories/calesthio/openmontage/versions/c8066452325cb57c8fc1ba8c2a71b6e8842e6b65/manifest.json
- Checked: 2026-10-19; readme and license checked in archived commit

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:calesthio/openmontage", "label": "OpenMontage", "type": "project"},
    {"id": "concept:agentic-video-production", "label": "Agent 编排的视频制作", "type": "concept"},
    {"id": "component:openmontage-backlot", "label": "Backlot 看板", "type": "component"},
    {"id": "workflow:human-approval-gates", "label": "人工审批节点", "type": "workflow"},
    {"id": "runtime:remotion", "label": "Remotion", "type": "technology"},
    {"id": "runtime:hyperframes", "label": "HyperFrames", "type": "technology"}
  ],
  "edges": [
    {"source": "project:calesthio/openmontage", "target": "concept:agentic-video-production", "relation": "README 描述 coding assistant 编排多阶段视频制作", "status": "source_claim", "evidence": "https://github.com/calesthio/OpenMontage/blob/c8066452325cb57c8fc1ba8c2a71b6e8842e6b65/README.md"},
    {"source": "project:calesthio/openmontage", "target": "component:openmontage-backlot", "relation": "README 描述 Backlot 看板", "status": "source_claim", "evidence": "https://github.com/calesthio/OpenMontage/blob/c8066452325cb57c8fc1ba8c2a71b6e8842e6b65/README.md"},
    {"source": "project:calesthio/openmontage", "target": "workflow:human-approval-gates", "relation": "README 描述关键创作阶段的人工作审阅", "status": "source_claim", "evidence": "https://github.com/calesthio/OpenMontage/blob/c8066452325cb57c8fc1ba8c2a71b6e8842e6b65/README.md"},
    {"source": "project:calesthio/openmontage", "target": "runtime:remotion", "relation": "README 提及 Remotion 视频渲染", "status": "source_claim", "evidence": "https://github.com/calesthio/OpenMontage/blob/c8066452325cb57c8fc1ba8c2a71b6e8842e6b65/README.md"},
    {"source": "project:calesthio/openmontage", "target": "runtime:hyperframes", "relation": "README 提及 HyperFrames 并说明 Node.js 22 要求", "status": "source_claim", "evidence": "https://github.com/calesthio/OpenMontage/blob/c8066452325cb57c8fc1ba8c2a71b6e8842e6b65/README.md"}
  ]
}
```
