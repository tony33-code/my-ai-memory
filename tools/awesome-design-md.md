---
type: github
status: processed
created: 2026-12-03
card_id: awesome-design-md
subcategory: 开发与设计参考
graph_include: true
summary: 收集 134 份网站风格 DESIGN.md，用颜色、字体、组件和布局规则为 AI UI 生成提供外观约束。
key_points:
- DESIGN.md 是可复制到项目根目录的纯 Markdown 指南，README 定义了视觉主题、色彩、字体、组件、布局和响应式等九类内容。
- 固定 commit 的代码树有 134 份 DESIGN.md；README 说每项还有两种 HTML 预览，但该归档树中没有预览 HTML 文件。
- 仓库采用 MIT 许可；README 将材料称为从公开网站提取的参考，并声明不主张网站视觉身份的所有权。
repositories:
- https://github.com/VoltAgent/awesome-design-md
- https://github.com/voltagent/awesome-design-md
archive_manifests:
- storage/repositories/voltagent/awesome-design-md/versions/dd50aa80080529ed23ef8e5a908e3fbd298ce625/manifest.json
record_kind: knowledge_card
discovery_urls:
- https://github.com/VoltAgent/awesome-design-md
---

# Awesome DESIGN.md

## 内容与用法

该仓库提供网站外观风格的 Markdown 参考，供 AI 编码代理或 Google Stitch 在生成 UI 时读取。README 将每份文件描述为设计语言说明，而不是项目构建指令；其章节包含视觉氛围、语义色彩、字体层级、组件状态、间距与网格、阴影、反模式、响应式规则和提示词参考。使用方法是把选定网站的 `DESIGN.md` 放到项目根目录，再要求代理按其设计约束实现界面。

## 核对结果

README 的计数为 134；固定 commit 的 Git 树同样包含 134 个 `DESIGN.md`，分属 134 个站点目录。README 还称每个站点含 `preview.html` 和 `preview-dark.html`，但本次完整归档的 223 条路径中没有预览 HTML 文件；这些预览未包含在所核对的 Git 树中。

README 将内容描述为从公开网站提取的设计参考，按 MIT 许可发布，并注明材料按现状提供且不主张网站视觉身份的所有权。具体站点样式和品牌资产仍应结合目标站点与使用场景审查。

## 限制

本次核对固定 commit 的 README、许可和目录树，未逐站比对实时网站，也未用这些文件生成或测试 UI。设计细节可能随网站改版而变化。

## 来源

- Repository: https://github.com/VoltAgent/awesome-design-md
- Discovery URL: https://github.com/VoltAgent/awesome-design-md
- README: https://github.com/VoltAgent/awesome-design-md/blob/dd50aa80080529ed23ef8e5a908e3fbd298ce625/README.md
- Capture record: `tools/2026-12-02-182755.md`
- Archived code: `storage/repositories/voltagent/awesome-design-md/`
- Commit: `dd50aa80080529ed23ef8e5a908e3fbd298ce625`
- Checked: 2026-12-03
- Archive: complete, 223 tracked paths; 134 DESIGN.md files; no LFS objects or submodules.

## Graph Relations

```knowledge-graph
{
  "nodes": [
    {
      "id": "project:voltagent/awesome-design-md",
      "label": "Awesome DESIGN.md",
      "type": "project"
    },
    {
      "id": "format:design-md",
      "label": "DESIGN.md",
      "type": "file_format"
    },
    {
      "id": "workflow:ai-ui-generation",
      "label": "AI UI 生成",
      "type": "workflow"
    },
    {
      "id": "source:public-website-styles",
      "label": "公开网站设计样式",
      "type": "source_material"
    }
  ],
  "edges": [
    {
      "source": "project:voltagent/awesome-design-md",
      "target": "format:design-md",
      "relation": "README 将 DESIGN.md 描述为供设计代理读取的 Markdown 外观规则",
      "status": "source_claim",
      "evidence": "https://github.com/VoltAgent/awesome-design-md/blob/dd50aa80080529ed23ef8e5a908e3fbd298ce625/README.md"
    },
    {
      "source": "project:voltagent/awesome-design-md",
      "target": "workflow:ai-ui-generation",
      "relation": "README 建议将选定文件放入项目根目录并要求 AI 代理按其生成 UI",
      "status": "source_claim",
      "evidence": "https://github.com/VoltAgent/awesome-design-md/blob/dd50aa80080529ed23ef8e5a908e3fbd298ce625/README.md"
    },
    {
      "source": "project:voltagent/awesome-design-md",
      "target": "source:public-website-styles",
      "relation": "README 称集合内容依据公开网站样式整理",
      "status": "source_claim",
      "evidence": "https://github.com/VoltAgent/awesome-design-md/blob/dd50aa80080529ed23ef8e5a908e3fbd298ce625/README.md"
    }
  ]
}
```
