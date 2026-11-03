---
type: x
status: processed
created: 2026-10-15
record_kind: knowledge_card
card_id: toonflow-app
subcategory: AI 视频与动画制作
graph_include: true
summary: "Toonflow-app 面向 AI 短剧、动画与短视频创作，提供剧本/分镜画布、素材管理和生成能力。X 中约 2 小时、¥130 是作者自述；本机未运行。"
key_points:
- "技术栈包括 Vue、TypeScript 和桌面应用，支持模型、Agent、MCP 与插件集成。"
- "项目许可为 MIT；生成费用取决于模型和服务。"
- "约 2 小时/¥130 的制作示例来自原帖作者，未复现。"
repositories:
- https://github.com/HBAI-Ltd/Toonflow-app
- https://github.com/hbai-ltd/toonflow-app
archive_manifests:
- storage/repositories/hbai-ltd/toonflow-app/versions/d2e94aca7b59659ff6b4ca15f03cf134ec7f0e1d/manifest.json
discovery_urls:
- https://x.com/manorgw/status/2110369785263595812?s=12
---

# Toonflow-app

## 项目要点

Toonflow-app 是面向 AI 短剧、动画和短视频制作的无限画布应用，把剧本、故事板、角色、场景、素材与生成任务放在同一工作区。用户从故事构思开始组织画面，再连接图像/视频模型完成素材生成；本地部署、Agent/MCP 和插件可扩展制作流程，具体能力按固定 README 说明。

无限画布可组织剧本、故事板、角色、场景和素材，并支持图像/视频生成、本地部署、模型集成及 Agent/MCP/插件扩展。README 标注支持 21 种界面语言，许可为 MIT。内容依据[固定版本文档](https://github.com/HBAI-Ltd/Toonflow-app/blob/d2e94aca7b59659ff6b4ca15f03cf134ec7f0e1d/README.md)。

## 核实结果

X 作者称约 2 小时制作、花费约 ¥130；这是个人自述，非独立测量：[原帖](https://x.com/manorgw/status/2110369785263595812?s=12)。

## 判断

项目结构可供研究 AI 视频编辑器与素材组织方式。开源代码不意味着图像/视频生成服务免费；质量、成本和本地部署体验未验证。

## 限制

没有构建或运行项目；模型服务、生成质量、语言数量和作者报告的制作成本未独立核实。

## 来源

- Repository: https://github.com/HBAI-Ltd/Toonflow-app
- Discovery URL: https://x.com/manorgw/status/2110369785263595812?s=12
- Inbox record: tools/2026-10-15-182848.md
- Captured commit: d2e94aca7b59659ff6b4ca15f03cf134ec7f0e1d
- README: https://github.com/HBAI-Ltd/Toonflow-app/blob/d2e94aca7b59659ff6b4ca15f03cf134ec7f0e1d/README.md
- Archive manifest: storage/repositories/hbai-ltd/toonflow-app/versions/d2e94aca7b59659ff6b4ca15f03cf134ec7f0e1d/manifest.json
- Checked: 2026-10-19; manifest 标记 complete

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
