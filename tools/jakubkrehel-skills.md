---
type: github
status: processed
created: 2026-12-01
record_kind: knowledge_card
card_id: jakubkrehel-skills
subcategory: 开发与设计参考
graph_include: true
summary: 一组 Agent Skills，用于设计、构建和审阅网页界面，覆盖可访问性、布局、文案、排版、色彩、细节与动效。
key_points:
- 仓库包含 16 项技能；better-interface 汇总多个设计领域并输出排序后的审阅报告。
- interface-review 用于用户发起的分支、PR 或未提交改动审阅，better-interface 会将这类请求转交给它。
- 通过 npx skills add jakubkrehel/skills 安装；这些文件提供 Agent 工作流程，不是独立 UI 组件库。
repositories:
- https://github.com/jakubkrehel/skills
archive_manifests:
- storage/repositories/jakubkrehel/skills/versions/672ae44ace6aaed65b86cbb1e2fd6fbea0e79578/manifest.json
discovery_urls:
- https://github.com/jakubkrehel/skills
---

# Jakub Krehel Skills：界面设计 Agent Skills

## 项目要点

该仓库汇集 16 项面向界面设计与开发的 Agent Skill，涵盖无障碍、布局、界面文案、字体、颜色、视觉细节和动效，也提供 Figma 设计实现、界面解释、状态检查、变体构建及项目改进工作流。

better-interface 负责协调多个领域的审阅并合并为按影响排序的报告；细分领域规则由对应的 better-* Skill 提供。仓库把分支、PR 和未提交改动审阅交给单独的 interface-review；该流程由用户发起。安装命令为 npx skills add jakubkrehel/skills。

## 限制

- 这些内容是供支持 Agent Skills 的工具读取的工作指令，不包含独立界面组件或设计系统。
- README 将若干流程标为用户发起；better-interface 不自行启动 interface-review。
- 本次检查了固定版本 README、better-interface 指南、许可证和归档清单，未在实际 Agent 或项目中安装运行。

## 来源

- Repository: https://github.com/jakubkrehel/skills
- Discovery URL: https://github.com/jakubkrehel/skills
- Capture record: tools/2026-11-30-114302.md
- Archived code: storage/repositories/jakubkrehel/skills/mirror.git
- Captured commit: 672ae44ace6aaed65b86cbb1e2fd6fbea0e79578
- README: https://github.com/jakubkrehel/skills/blob/672ae44ace6aaed65b86cbb1e2fd6fbea0e79578/README.md
- Skill guide: https://github.com/jakubkrehel/skills/blob/672ae44ace6aaed65b86cbb1e2fd6fbea0e79578/skills/better-interface/SKILL.md
- Checked: 2026-12-01; manifest complete, no warnings or submodules, no Git LFS pointer files
- License: MIT

## Knowledge Graph

~~~knowledge-graph
{
  "nodes": [
    {"id": "project:jakubkrehel/skills", "label": "Jakub Krehel Skills", "type": "project"},
    {"id": "collection:agent-ui-skills", "label": "Interface design Agent Skills", "type": "agent_skill_collection"},
    {"id": "skill:better-interface", "label": "better-interface", "type": "agent_skill"},
    {"id": "skill:interface-review", "label": "interface-review", "type": "agent_skill"},
    {"id": "domain:ui-accessibility-layout-motion", "label": "Accessibility, layout and motion", "type": "design_domain"}
  ],
  "edges": [
    {"source": "project:jakubkrehel/skills", "target": "collection:agent-ui-skills", "relation": "README lists a collection of interface design and implementation skills", "status": "source_claim", "evidence": "https://github.com/jakubkrehel/skills/blob/672ae44ace6aaed65b86cbb1e2fd6fbea0e79578/README.md"},
    {"source": "collection:agent-ui-skills", "target": "skill:better-interface", "relation": "README lists better-interface as a consolidated interface review skill", "status": "source_claim", "evidence": "https://github.com/jakubkrehel/skills/blob/672ae44ace6aaed65b86cbb1e2fd6fbea0e79578/README.md"},
    {"source": "skill:better-interface", "target": "skill:interface-review", "relation": "better-interface guide routes code change reviews to interface-review", "status": "source_claim", "evidence": "https://github.com/jakubkrehel/skills/blob/672ae44ace6aaed65b86cbb1e2fd6fbea0e79578/skills/better-interface/SKILL.md"},
    {"source": "collection:agent-ui-skills", "target": "domain:ui-accessibility-layout-motion", "relation": "README identifies accessibility, layout and motion among covered domains", "status": "source_claim", "evidence": "https://github.com/jakubkrehel/skills/blob/672ae44ace6aaed65b86cbb1e2fd6fbea0e79578/README.md"}
  ]
}
~~~
