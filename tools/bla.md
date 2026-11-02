---
type: github
status: processed
created: 2026-11-02
record_kind: knowledge_card
card_id: bla
subcategory: 开发与设计参考
graph_include: true
summary: BLA 面向软件所有者，为发布构建增加对抗 AI 逆向分析的诱饵、资源限制与混淆层。
key_points:
- README 将一键 harden 流程描述为 audit、protect、verify，并提供 CLI 与 MCP/Agent 接入。
- 项目区分真实 REA 实测、单元测试覆盖和基准估算；AMD GPU 对象格式目前标为跳过。
- 要求 Node.js 22.23.4 以上或 24.x，仓库许可证为 MIT；仅适用于有权保护的软件。
repositories:
- https://github.com/qybaihe/bla
archive_manifests:
- storage/repositories/qybaihe/bla/versions/970813a064c9e158c1712a80a7e92bcc38bec2f1/manifest.json
discovery_urls:
- https://github.com/qybaihe/bla
---

# BLA：对抗 AI 逆向分析的发布物保护

## 项目要点

固定版本 README 将 BLA 定位为软件所有者的 Counter-REA 工具：扫描构建产物，加入格式有效的诱饵和 canary，并通过资源预算压力让 AI 逆向分析器碰到容量、截断或歧义问题；主入口是 audit、protect、verify，可通过 CLI 或 MCP/Agent 调用。[README](https://github.com/qybaihe/bla/blob/970813a064c9e158c1712a80a7e92bcc38bec2f1/README.md) [CLI and MCP](https://github.com/qybaihe/bla/blob/970813a064c9e158c1712a80a7e92bcc38bec2f1/docs/cli-and-mcp.md)

## 限制

README 将证据分层：部分格式有真实 REA 运行记录；其他格式只是代码内测试/目录覆盖或本地基准估算，不能当成真实分析器实测。固定版本把 SPIR-V、CUDA fatbinary 和 AMD GPU 对象格式列为 skipped；PTX 文本仅用于基准展示，不等于 GPU 对象保护已验证。[REA validation](https://github.com/qybaihe/bla/blob/970813a064c9e158c1712a80a7e92bcc38bec2f1/docs/redteam/empirical-rea-validation.md) [README](https://github.com/qybaihe/bla/blob/970813a064c9e158c1712a80a7e92bcc2f1/README.md)

项目明确仅用于保护自己拥有或获准保护的软件。README 推荐 Node.js 22.23.4 以上或 24.x；固定版本根许可证为 MIT。[Disclaimer](https://github.com/qybaihe/bla/blob/970813a064c9e158c1712a80a7e92bcc38bec2f1/DISCLAIMER.md) [LICENSE](https://github.com/qybaihe/bla/blob/970813a064c9e158c1712a80a7e92bcc38bec2f1/LICENSE)

本机未安装或运行 BLA。它不是 RX 9070 推理/训练工具；README 反而将 AMD GPU 对象格式列为未验证。

## 来源

- Repository: https://github.com/qybaihe/bla
- Discovery URL: https://github.com/qybaihe/bla
- Capture record: tools/2026-10-29-230945.md
- Archived code: storage/repositories/qybaihe/bla/mirror.git
- Commit: 970813a064c9e158c1712a80a7e92bcc38bec2f1
- Archive manifest: storage/repositories/qybaihe/bla/versions/970813a064c9e158c1712a80a7e92bcc38bec2f1/manifest.json
- Checked: 2026-11-02; manifest reports complete, without warnings or submodules.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:qybaihe/bla", "label": "BLA", "type": "project"},
    {"id": "capability:counter-ai-reverse-engineering", "label": "对抗 AI 逆向分析", "type": "capability"},
    {"id": "runtime:nodejs", "label": "Node.js 22.23.4+ / 24.x", "type": "runtime"},
    {"id": "format:amd-gpu-object", "label": "AMD GPU 对象格式", "type": "format"},
    {"id": "license:mit", "label": "MIT", "type": "license"}
  ],
  "edges": [
    {"source": "project:qybaihe/bla", "target": "capability:counter-ai-reverse-engineering", "relation": "README 描述 audit、protect、verify 和诱饵/预算防护流程", "status": "source_claim", "evidence": "https://github.com/qybaihe/bla/blob/970813a064c9e158c1712a80a7e92bcc38bec2f1/README.md"},
    {"source": "project:qybaihe/bla", "target": "runtime:nodejs", "relation": "README 推荐 Node.js 22.23.4 以上或 24.x", "status": "source_claim", "evidence": "https://github.com/qybaihe/bla/blob/970813a064c9e158c1712a80a7e92bcc38bec2f1/README.md"},
    {"source": "project:qybaihe/bla", "target": "format:amd-gpu-object", "relation": "README 将 AMD GPU 对象格式列为 skipped", "status": "source_claim", "evidence": "https://github.com/qybaihe/bla/blob/970813a064c9e158c1712a80a7e92bcc38bec2f1/README.md"},
    {"source": "project:qybaihe/bla", "target": "license:mit", "relation": "固定版本根许可证为 MIT", "status": "verified", "evidence": "https://github.com/qybaihe/bla/blob/970813a064c9e158c1712a80a7e92bcc38bec2f1/LICENSE"}
  ]
}
```
