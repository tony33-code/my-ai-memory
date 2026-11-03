---
type: github
status: processed
created: 2026-10-29
record_kind: knowledge_card
card_id: blender-skills
subcategory: 开发与设计参考
graph_include: true
summary: Blender Skills 是一组面向 Blender 制作流程的 Agent 技能与参考资料；执行 Blender 操作需配置 Blender MCP addon，本机未验证。
key_points:
  - 包含 94 项技能和 175+ 参考文件。
  - 安装说明覆盖 Cursor、Claude Code、Kiro 和 Codex；实际控制 Blender 还需要 MCP addon。
  - 固定版本采用 MIT 许可。
repositories:
- https://github.com/arjun988/blender-skills
archive_manifests:
- storage/repositories/arjun988/blender-skills/versions/8f778d2405a214b508d4c7d80742be8e43acdd52/manifest.json
discovery_urls:
- https://github.com/arjun988/blender-skills
---

# Blender Skills：Blender agent 技能包

## 项目要点

Blender Skills 是给编码 Agent 使用的一组 Blender 操作指南，把自然语言建模要求拆成可执行的建模、材质、灯光、动画、优化和导出步骤。用户描述目标物件或场景后，由 `blender-director` 选择并串接相关技能，最终在 Blender 工程中生成或修改内容。

`blender-director` 会拆解任务，再串接建模、UV、材质、灯光、动画、优化和导出步骤。

## 判断

它适合作为 Blender 工作流指令和参考资料集合，而非独立建模软件或已验证的自动化服务。技能是否能按描述执行取决于客户端加载方式、Blender 版本、MCP addon 和工具权限；本次只核对了仓库文档，没有端到端实测。

## 限制

- 未安装技能包或 BlenderMCP addon，技能执行效果尚未验证。
- 每项技能所依赖的 Blender 版本、额外插件和资产要求需按具体技能文件核实。

## 相关项目

- 可用于整理 Blender agent 工作流，比较技能编排、MCP 交互和三维内容生产流程。

## 来源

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
