---
type: github
status: processed
created: 2026-10-25
record_kind: knowledge_card
card_id: soma-cad
subcategory: 开发与设计参考
graph_include: true
summary: 以 Python/CadQuery 代码和 CLI Agent 驱动参数化 CAD 建模的桌面应用，用户检查、测量并迭代模型。
key_points:
- README 将 SOMA 描述为桌面 CAD 工作区，不是自带模型 Agent 的独立服务。
- 项目可调用用户自行安装登录的 CLI Agent；模型订阅、选择和权限由用户配置。
- README 标注其为早期原型，安装包超过 1 GB 且尚未签名；本次未安装验证。
repositories:
- https://github.com/Kai-Jungsthoefel/SOMA
- https://github.com/kai-jungsthoefel/soma
archive_manifests:
- storage/repositories/kai-jungsthoefel/soma/versions/7c77addd3b7d043ec631c49478f5ed81d08bb683/manifest.json
discovery_urls:
- https://github.com/Kai-Jungsthoefel/SOMA
---

# SOMA：Agent 协作的参数化 CAD

## Overview

固定版本 README 将 SOMA（Solid Object Modeling with Agents）描述为与代码 Agent 协作设计参数化 3D 模型的桌面应用。Agent 以 Python 和 CadQuery 编写模型，SOMA 在变更后重建并展示结果，用户可以查看、测量和反馈修订。

## Category

通用软件 / CAD 与 3D 建模工具

## Source

- Repository: https://github.com/Kai-Jungsthoefel/SOMA
- Discovery URL: https://github.com/Kai-Jungsthoefel/SOMA
- Capture record: tools/2026-10-25-224310.md
- Archived code: storage/repositories/kai-jungsthoefel/soma/mirror.git
- Captured commit: 7c77addd3b7d043ec631c49478f5ed81d08bb683
- README: https://github.com/Kai-Jungsthoefel/SOMA/blob/7c77addd3b7d043ec631c49478f5ed81d08bb683/README.md
- Checked: 2026-10-28; manifest 标记 complete，无警告、子模块
- Access: 固定 commit、英文 README 和其他 README 已归档；未安装或运行

## Repository Description

README 自述 SOMA 提供代码工作区、终端、模型查看器、版本历史以及供 Agent 使用的规则和命令。它不是自带模型的 Agent；文档列出 Claude Code、OpenCode、Codex CLI、Gemini CLI 等可在本机运行的 CLI Agent，要求用户自行安装和登录。

README 描述的功能包括参数编辑、部件测量、剖切与爆炸视图、标准件、STEP 导入、制造技能、强度分析、动画和 STEP/STL/3MF/DXF/PDF 导出。文档提供 Windows、Linux 和 Apple Silicon macOS 安装包说明，并称安装包包含 Python、CadQuery、Git 和 CalculiX。

README 将当前版本称为早期原型，称安装占用超过 1 GB，软件包尚未签名；文档称主要在 Windows 开发和测试，Linux/macOS 使用较少。

## Verified Facts

- 固定 commit 为 7c77addd3b7d043ec631c49478f5ed81d08bb683；归档 manifest 标记 complete，无警告和子模块。
- README 描述 Python/CadQuery 建模与用户操作桌面查看器的交互方式；上述功能未在本机验证。
- README 明确声明“早期原型”、未签名安装包和跨平台使用程度差异；这些均为仓库文档自述。

## Analysis

它把代码 Agent 的迭代能力接入 CAD 查看和反馈环节，适合用简短需求生成可检查、可导出的参数化模型。实际价值取决于模型重建可靠性、Agent 执行权限和生成代码的可审查性；README 不能代替本机功能或安全评估。

## Unknowns and Limits

- 未安装应用、运行 CadQuery、导出模型或验证 FEM、动画等功能。
- 未核验各平台安装包、软件依赖及上游 CLI Agent 的兼容性。
- README 报告的包体积和原型状态没有通过本机安装核对。

## Relation To My Research

- 与 tools/solidcraft.md 的 CAD/3D 几何方向相关；SOMA 更强调 Agent 按代码迭代生成模型。

## Research Value and Risks

中等参考价值：可以考察 Agent 操作 CAD 的交互设计和参数化建模工作流。生成代码仍需人工审阅；早期原型和未签名安装包状态需要纳入部署判断。

## Next Action

- [ ] 如需试用，先核验发行包来源与签名，再在隔离模型目录检查最小 CadQuery 输出。

## Knowledge Graph

~~~knowledge-graph
{
  "nodes": [
    {"id": "project:kai-jungsthoefel/soma", "label": "SOMA", "type": "project"},
    {"id": "library:cadquery", "label": "CadQuery", "type": "library"},
    {"id": "workflow:agent-assisted-cad", "label": "Agent 协作 CAD 建模", "type": "workflow"},
    {"id": "tool:cli-agent", "label": "本地 CLI Agent", "type": "agent"}
  ],
  "edges": [
    {"source": "project:kai-jungsthoefel/soma", "target": "library:cadquery", "relation": "README 描述模型使用 Python/CadQuery", "status": "source_claim", "evidence": "https://github.com/Kai-Jungsthoefel/SOMA/blob/7c77addd3b7d043ec631c49478f5ed81d08bb683/README.md"},
    {"source": "project:kai-jungsthoefel/soma", "target": "workflow:agent-assisted-cad", "relation": "README 描述用户与 Agent 迭代 CAD 模型", "status": "source_claim", "evidence": "https://github.com/Kai-Jungsthoefel/SOMA/blob/7c77addd3b7d043ec631c49478f5ed81d08bb683/README.md"},
    {"source": "workflow:agent-assisted-cad", "target": "tool:cli-agent", "relation": "README 要求 Agent 在本地 CLI 中运行", "status": "source_claim", "evidence": "https://github.com/Kai-Jungsthoefel/SOMA/blob/7c77addd3b7d043ec631c49478f5ed81d08bb683/README.md"}
  ]
}
~~~
