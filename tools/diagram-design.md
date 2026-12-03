---
type: github
status: processed
created: 2026-12-04
record_kind: knowledge_card
card_id: diagram-design
subcategory: 视觉设计与图片生成
graph_include: true
summary: Diagram Design 将自然语言需求或既有图表转成品牌化的单文件 HTML/SVG 图解，供编码 Agent 使用。
key_points:
- README 列出 54 种图型，并支持导入 draw.io、Mermaid、Excalidraw、PlantUML；可导出 PNG/SVG。
- 生成物不是可拖拽的源格式；持续变更并需代码审阅的 Git 文档，README 建议继续用 Mermaid。
- 首次在新项目生成图时会检查风格指南；仍为默认样式时，技能要求先询问是否定制或保留默认。
- 固定版本采用 MIT；隐私声明称项目不运营服务器或遥测，但图中字体会请求 Google Fonts。
repositories:
- https://github.com/cathrynlavery/diagram-design
archive_manifests:
- storage/repositories/cathrynlavery/diagram-design/versions/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/manifest.json
discovery_urls:
- https://github.com/cathrynlavery/diagram-design
---

# Diagram Design：Agent 图解技能

## 项目要点

固定 commit 的 README 将 Diagram Design 描述为一组 Agent Skill、HTML 模板和本地脚本：Agent 根据需求选择图型，按品牌规则排版，并写出带 inline SVG 的单个 HTML 文件。README 列出 54 种图型，包括架构图、流程图、时序图、状态机、ER 图、甘特图、数据图表和 UML。

仓库支持从 draw.io、Mermaid、Excalidraw、PlantUML 图表重绘，并将结果导出为 SVG 或 PNG。SKILL.md 要求在新项目首次制图前检查风格指南；默认配色仍未定制时，先让用户选择网站、设计文件、色值或保留默认。适配后的项目可保存品牌 profile。

README 指出输出适合发布的图解，但不是可编辑的图表源格式：没有可供代码审阅的文本差异，也不能像画布那样拖动节点。对需要每个迭代都在 Git 中维护的文档，README 建议用 Mermaid。图的布局和质量还受所用模型影响，同一提示可能产生不同结果。

## 数据与网络

固定 commit 的 PRIVACY.md（2026-10-01）声明插件没有自有服务器、账号、分析或遥测；提示词和输入文件仍由所用 Agent 提供方处理。默认字体引用 Google Fonts，浏览器访问时会向 Google 暴露访问者 IP 和浏览器信息；品牌 onboarding 只有在用户要求时才会抓取指定网站。移除字体链接或离线打开可改用系统字体。

## 来源

- Repository: https://github.com/cathrynlavery/diagram-design
- Discovery URL: https://github.com/cathrynlavery/diagram-design
- Capture record: `tools/2026-12-03-154139.md`
- Archived code: `storage/repositories/cathrynlavery/diagram-design/mirror.git`
- Commit: `8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6`
- README: https://github.com/cathrynlavery/diagram-design/blob/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/README.md
- Skill instructions: https://github.com/cathrynlavery/diagram-design/blob/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/skills/diagram-design/SKILL.md
- Privacy policy: https://github.com/cathrynlavery/diagram-design/blob/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/PRIVACY.md
- License: https://github.com/cathrynlavery/diagram-design/blob/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/LICENSE
- Archive manifest: `storage/repositories/cathrynlavery/diagram-design/versions/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/manifest.json`
- Archive check: complete; 823 Git tree files, no LFS pointers or submodules.
- Checked: 2026-12-04. The repository files were reviewed; diagram generation was not run.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:cathrynlavery/diagram-design", "label": "Diagram Design", "type": "project"},
    {"id": "format:html-inline-svg", "label": "HTML with inline SVG", "type": "output_format"},
    {"id": "format:diagram-imports", "label": "draw.io, Mermaid, Excalidraw, PlantUML", "type": "input_formats"},
    {"id": "service:google-fonts", "label": "Google Fonts", "type": "external_service"},
    {"id": "license:mit", "label": "MIT", "type": "license"}
  ],
  "edges": [
    {"source": "project:cathrynlavery/diagram-design", "target": "format:html-inline-svg", "relation": "README describes single-file HTML with inline SVG output and PNG/SVG export", "status": "source_claim", "evidence": "https://github.com/cathrynlavery/diagram-design/blob/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/README.md"},
    {"source": "project:cathrynlavery/diagram-design", "target": "format:diagram-imports", "relation": "README lists imports from draw.io, Mermaid, Excalidraw and PlantUML", "status": "source_claim", "evidence": "https://github.com/cathrynlavery/diagram-design/blob/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/README.md"},
    {"source": "project:cathrynlavery/diagram-design", "target": "service:google-fonts", "relation": "Privacy policy says generated diagrams load fonts from Google Fonts", "status": "source_claim", "evidence": "https://github.com/cathrynlavery/diagram-design/blob/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/PRIVACY.md"},
    {"source": "project:cathrynlavery/diagram-design", "target": "license:mit", "relation": "Fixed commit LICENSE file contains the MIT License", "status": "verified", "evidence": "https://github.com/cathrynlavery/diagram-design/blob/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/LICENSE"}
  ]
}
```
