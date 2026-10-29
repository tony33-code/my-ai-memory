---
type: github
status: processed
created: 2026-10-29
record_kind: knowledge_card
card_id: blender-skills
subcategory: 开发与设计参考
graph_include: true
summary: Blender Skills 是面向 Blender 艺术与制作流程的 agent 技能包。固定版本 README 自述包含 94 项技能和 175+
  参考文件，可通过 Blender MCP 执行建模、制作、动画和导出工作流；安装说明支持 Cursor、Claude Code、Kiro 和 Codex。
key_points:
- 固定归档 commit 为 8f778d2405a214b508d4c7d80742be8e43acdd52，manifest 标记归档完整。
- README 自述技能包含 94 项技能，覆盖建模、制作、技术、管线、风格和游戏类型。
- 执行 Blender 操作需要 Blender MCP addon；本次未安装 addon 或执行技能。
- README 标注 MIT，并称 marketplace listing 在该版本时仍处于 Anthropic 审核中。
repositories:
- https://github.com/arjun988/blender-skills
archive_manifests:
- storage/repositories/arjun988/blender-skills/versions/8f778d2405a214b508d4c7d80742be8e43acdd52/manifest.json
discovery_urls:
- https://github.com/arjun988/blender-skills
---

# Blender Skills：Blender agent 技能包

## Overview

固定版本 README 将项目描述为 94 项 Blender 专业技能与参考资料组成的 agent 技能包，覆盖建模、制作、技术、管线、艺术风格和游戏玩法方向。README 说技能可用于 Cursor、Claude Code、Kiro 和 Codex，并通过 Blender MCP addon 在 Blender 中执行；以上是项目文档自述，本次没有安装或运行技能。

## Category

AI 创作与三维制作工具 / 开发与设计参考

## Source

- Repository: https://github.com/arjun988/blender-skills
- Discovery URL: https://github.com/arjun988/blender-skills
- Capture record: `tools/2026-10-29-010415.md`
- Archived code: `storage/repositories/arjun988/blender-skills/mirror.git`
- Captured commit: `8f778d2405a214b508d4c7d80742be8e43acdd52`
- README: https://github.com/arjun988/blender-skills/blob/8f778d2405a214b508d4c7d80742be8e43acdd52/README.md
- License: https://github.com/arjun988/blender-skills/blob/8f778d2405a214b508d4c7d80742be8e43acdd52/LICENSE
- Archive manifest: `storage/repositories/arjun988/blender-skills/versions/8f778d2405a214b508d4c7d80742be8e43acdd52/manifest.json`
- Checked: 2026-10-29; manifest reports complete.
- Access: fixed-commit README and source tree are available.

## Repository Description

README 将其列为 94 项技能，提供由 `blender-director` 分析任务并串接建模、UV、材质、灯光、动画、优化和导出步骤的示例。它提供将技能目录复制到 Cursor、Claude Code、Kiro 或 Codex 技能路径的安装方式；要让技能通过 MCP 操作 Blender，还需安装 BlenderMCP addon 并按客户端配置连接。

README 标注版本 1.3.0，包含 175+ 参考文件，并在该固定版本写明 marketplace listing 正由 Anthropic 审核，暂时建议从 GitHub 直接安装。此状态只描述归档 commit 时 README 的表述，不能据此判断现在的 marketplace 审核状态。

## Verified Facts

- 固定归档 commit 为 `8f778d2405a214b508d4c7d80742be8e43acdd52`，manifest 标记 complete。
- 固定版本 LICENSE 为 MIT License。
- README 列出 94 项技能和 175+ 参考文件，并提供不同 agent 客户端的复制安装步骤。
- Blender 侧执行依赖 Blender MCP addon；本次只归档阅读，没有配置 Blender、安装 addon 或验证技能效果。

## Analysis

它适合作为 Blender 工作流指令和参考资料集合，而非独立建模软件或已验证的自动化服务。技能是否能按描述执行取决于客户端加载方式、Blender 版本、MCP addon 和工具权限；本次只核对了仓库文档，没有端到端实测。

## Unknowns and Limits

- 本机没有安装技能包或 BlenderMCP addon；94 项技能的可用性、维护质量和生成结果未逐项测试。
- README 提及的 marketplace 审核状态可能已变化；这里只记录固定 commit 中的原文。
- 每项技能所依赖的 Blender 版本、额外插件和资产要求需按具体技能文件核实。

## Relation To My Research

- 可用于整理 Blender agent 工作流，比较技能编排、MCP 交互和三维内容生产流程。

## Research Value and Risks

它汇集了较多细分制作指令，适合寻找 Blender 自动化工作流和 agent 技能范例。技能文档不能代替对执行结果、资产授权、Blender 版本和 MCP 权限的实际检查。

## Next Action

- [ ] 选择一项目标技能，核对该技能的具体依赖和 Blender 版本，再在隔离项目中试跑。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:arjun988/blender-skills", "label": "Blender Skills", "type": "project"},
    {"id": "integration:blender-mcp", "label": "Blender MCP", "type": "integration"},
    {"id": "workflow:3d-content-production", "label": "三维内容制作工作流", "type": "workflow"}
  ],
  "edges": [
    {"source": "project:arjun988/blender-skills", "target": "integration:blender-mcp", "relation": "README 将 Blender MCP addon 列为直接在 Blender 中执行技能所需集成", "status": "source_claim", "evidence": "https://github.com/arjun988/blender-skills/blob/8f778d2405a214b508d4c7d80742be8e43acdd52/README.md"},
    {"source": "project:arjun988/blender-skills", "target": "workflow:3d-content-production", "relation": "README 展示建模、UV、材质和导出等可编排工作流", "status": "source_claim", "evidence": "https://github.com/arjun988/blender-skills/blob/8f778d2405a214b508d4c7d80742be8e43acdd52/README.md"}
  ]
}
```
