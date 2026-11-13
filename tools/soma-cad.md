---
type: github
status: processed
created: 2026-10-25
record_kind: knowledge_card
card_id: soma-cad
subcategory: 开发与设计参考
graph_include: true
summary: SOMA 是一款 Agent 协作的参数化 CAD 桌面工作区；项目仍是早期原型，本机未安装验证。
key_points:
  - Agent 用 Python/CadQuery 生成模型，用户可在桌面界面查看、测量和迭代。
  - 不自带模型 Agent；CLI Agent、账号、模型与权限由用户配置。
  - 安装包超过 1 GB 且尚未签名；文档称主要在 Windows 开发和测试。
repositories:
- https://github.com/Kai-Jungsthoefel/SOMA
- https://github.com/kai-jungsthoefel/soma
archive_manifests:
- storage/repositories/kai-jungsthoefel/soma/versions/7c77addd3b7d043ec631c49478f5ed81d08bb683/manifest.json
discovery_urls:
- https://github.com/Kai-Jungsthoefel/SOMA
---

# SOMA：Agent 协作的参数化 CAD

## 项目要点

SOMA 是面向 Agent 协作的参数化 CAD 桌面工作区，把代码编辑、终端、三维查看器和模型历史放在一起，让 Agent 能按规则修改几何而用户仍可检查结果。用户描述零件目标或调整参数，Agent 调用建模命令后可查看剖切、尺寸和装配状态，再导出制造文件；早期原型的边界见下文。

SOMA 提供代码工作区、终端、模型查看器、版本历史，以及供 Agent 使用的规则和命令。

功能包括参数编辑、部件测量、剖切与爆炸视图、标准件、STEP 导入、制造技能、强度分析、动画和 STEP/STL/3MF/DXF/PDF 导出。文档提供 Windows、Linux 和 Apple Silicon macOS 安装包说明，并称安装包包含 Python、CadQuery、Git 和 CalculiX。

## 判断

它把代码 Agent 的迭代能力接入 CAD 查看和反馈环节，适合用简短需求生成可检查、可导出的参数化模型。实际价值取决于模型重建可靠性、Agent 执行权限和生成代码的可审查性；README 不能代替本机功能或安全评估。

## 限制

- 未运行 CadQuery、导出模型或验证 FEM、动画等功能。
- 未核验各平台安装包、软件依赖及上游 CLI Agent 的兼容性。

## 相关项目

- 与 tools/solidcraft.md 的 CAD/3D 几何方向相关；SOMA 更强调 Agent 按代码迭代生成模型。

## 来源

- Repository: https://github.com/Kai-Jungsthoefel/SOMA
- Discovery URL: https://github.com/Kai-Jungsthoefel/SOMA
- Capture record: tools/2026-10-25-224310.md
- Archived code: storage/repositories/kai-jungsthoefel/soma/mirror.git
- Captured commit: 7c77addd3b7d043ec631c49478f5ed81d08bb683
- README: https://github.com/Kai-Jungsthoefel/SOMA/blob/7c77addd3b7d043ec631c49478f5ed81d08bb683/README.md
- Checked: 2026-10-28; manifest 标记 complete，无警告、子模块
- Access: 固定 commit、英文 README 和其他 README 已归档；未安装或运行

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
