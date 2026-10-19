---
type: x
status: processed
created: 2026-10-15
record_kind: knowledge_card
card_id: toonflow-app
subcategory: AI 视频与动画制作
graph_include: true
summary: Toonflow-app 是 AI 短剧、动画与短视频创作项目，README 描述无限画布、剧本/分镜、素材管理和生成能力。X 中约 2 小时/¥130
  是作者自述；本机未运行。
key_points:
- 推文对应仓库核实为 HBAI-Ltd/Toonflow-app，固定 commit 已归档。
- README 描述 Vue/TypeScript、桌面应用及模型、Agent/MCP/插件集成。
- README 声明 MIT；生成成本取决于模型和服务。
repositories:
- https://github.com/HBAI-Ltd/Toonflow-app
- https://github.com/hbai-ltd/toonflow-app
archive_manifests:
- storage/repositories/hbai-ltd/toonflow-app/versions/d2e94aca7b59659ff6b4ca15f03cf134ec7f0e1d/manifest.json
discovery_urls:
- https://x.com/manorgw/status/2110369785263595812?s=12
---

# Toonflow-app

## Overview

AI 短剧、动画与短视频创作项目。X 帖推荐的实际仓库已核实为 HBAI-Ltd/Toonflow-app，而不是另一个猜测仓库。

## Source

- Repository: https://github.com/HBAI-Ltd/Toonflow-app
- Discovery URL: https://x.com/manorgw/status/2110369785263595812?s=12
- Inbox record: tools/2026-10-15-182848.md
- Captured commit: d2e94aca7b59659ff6b4ca15f03cf134ec7f0e1d
- README: https://github.com/HBAI-Ltd/Toonflow-app/blob/d2e94aca7b59659ff6b4ca15f03cf134ec7f0e1d/README.md
- Archive manifest: storage/repositories/hbai-ltd/toonflow-app/versions/d2e94aca7b59659ff6b4ca15f03cf134ec7f0e1d/manifest.json
- Checked: 2026-10-19; manifest 标记 complete

## Repository Description

README 自述无限画布用于组织剧本、故事板、角色、场景和素材，支持图像/视频生成、本地部署和模型集成，并介绍 Agent/MCP/插件扩展。README 声称支持 21 种 UI 语言且采用 MIT。内容以[固定版本 README](https://github.com/HBAI-Ltd/Toonflow-app/blob/d2e94aca7b59659ff6b4ca15f03cf134ec7f0e1d/README.md)为依据。

## Verified Facts

X 作者称约 2 小时制作、花费约 ¥130；这是个人自述，非独立测量：[原帖](https://x.com/manorgw/status/2110369785263595812?s=12)。

## Analysis

项目结构可供研究 AI 视频编辑器与素材组织方式。开源代码不意味着图像/视频生成服务免费；质量、成本和本地部署体验未验证。

## Unknowns and Limits

没有构建或运行项目；模型服务、生成质量、语言数量和作者报告的制作成本未独立核实。

## Knowledge Graph

```knowledge-graph
{
  "nodes":[
    {"id":"project:hbai-ltd/toonflow-app","label":"Toonflow-app","type":"project"},
    {"id":"concept:ai-video-production","label":"AI 视频制作","type":"concept"},
    {"id":"concept:storyboard-canvas","label":"故事板与无限画布","type":"concept"}
  ],
  "edges":[
    {"source":"project:hbai-ltd/toonflow-app","target":"concept:ai-video-production","relation":"README 描述 AI 短视频和动画创作","status":"source_claim","evidence":"https://github.com/HBAI-Ltd/Toonflow-app/blob/d2e94aca7b59659ff6b4ca15f03cf134ec7f0e1d/README.md"},
    {"source":"project:hbai-ltd/toonflow-app","target":"concept:storyboard-canvas","relation":"README 描述用画布组织剧本和分镜","status":"source_claim","evidence":"https://github.com/HBAI-Ltd/Toonflow-app/blob/d2e94aca7b59659ff6b4ca15f03cf134ec7f0e1d/README.md"}
  ]
}
```
