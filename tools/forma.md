---
type: github
status: processed
created: 2026-12-04
record_kind: knowledge_card
card_id: forma
subcategory: 开发与设计参考
graph_include: true
summary: Forma 是面向 AI Agent 的纯 Rust 无头多面体建模引擎，提供 CLI、WASM 和 MCP 调用入口。
key_points:
- Forma-Pipe 以声明式管线组合几何操作，并提供语义边/面选择器、严格流形检查和事务快照。
- 支持 GLB/OBJ/STL 导入和 GLB/OBJ/STL/3MF/STEP/SVG/PNG 导出；STEP 为平面多面体实体，不含解析曲面。
- README 报告与 Blender 的多模型比较结果；当前数据为项目自述，仓库中的独立验证报告明确标为 v0.2 历史快照。
- 固定版本 LICENSE 为 GPL-3.0-or-later。
repositories:
- https://github.com/wrong-nebula/forma
archive_manifests:
- storage/repositories/wrong-nebula/forma/versions/c4d877535629972e64a7b13c8d0bb54e3131d06c/manifest.json
discovery_urls:
- https://github.com/wrong-nebula/forma
---

# Forma：AI Agent 多面体建模引擎

## 项目要点

固定 commit 的 README 将 Forma 描述为纯 Rust 建模引擎，用一个轻量 headless 工作流替代 Blender 的部分建模、布尔运算与预览流程。Forma-Pipe 用声明式语句串联基本体和操作（例如 `box | bevel | shell | cut`），通过 `vertical`、`top_rim` 等语义选择器指定边和面，避免依赖脆弱的顶点编号。

项目提供 `forma` 命令行、npm/WASM 库和 `forma-mcp` MCP 服务；MCP 公开 eval、inspect、tx、export 等工具。README 还列出内置零 GPU 预览渲染器和 SVG 工程蓝图导出。可选 `forma-server` HTTP worker 位于独立 crate，README 称其不增加核心 CLI、MCP 或 WASM 包的体积。

README 列出的导入格式为 GLB、OBJ、STL；输出包含 GLB、OBJ、STL、3MF、STEP、SVG、PNG，以及通过可选 Blender bridge 输出 BLEND。单位默认按米解释；README 说明 3MF 和 STEP 保留声明单位，GLB 导出换算为米。STEP 目前输出平面多边形面实体，不包含解析圆柱或 NURBS 曲面。

## 基准与验证范围

README 报告了 12 个近期模型、9 个模型实验室的 Blender 5.3 对比，覆盖 6 类模型任务、最多 3 次尝试，并称使用 trimesh 与 scipy 独立计算网格指标。其汇总表给出 Forma 95.5% Pass@3、Blender `bpy` 79.1%，并报告 completion tokens 减少 3.49 倍。这些结果是仓库发布的测试报告，本次未复跑。

仓库中的 `docs/VERIFICATION_REPORT.md` 标注为 v0.2 发布门槛的历史快照，并说明其中的二进制大小、RSS 和延迟数据早于后续功能。它不能直接作为当前 commit 的 v0.4 系列性能证明。当前核对确认固定 commit 的 Git 树与归档完整性，未构建或运行引擎。

## 来源

- Repository: https://github.com/wrong-nebula/forma
- Discovery URL: https://github.com/wrong-nebula/forma
- Capture record: `tools/2026-12-03-173422.md`
- Archived code: `storage/repositories/wrong-nebula/forma/mirror.git`
- Commit: `c4d877535629972e64a7b13c8d0bb54e3131d06c`
- README: https://github.com/wrong-nebula/forma/blob/c4d877535629972e64a7b13c8d0bb54e3131d06c/README.md
- Extended benchmark report: https://github.com/wrong-nebula/forma/blob/c4d877535629972e64a7b13c8d0bb54e3131d06c/docs/EXTENDED_BENCHMARK_REPORT.md
- Archived verification report: https://github.com/wrong-nebula/forma/blob/c4d877535629972e64a7b13c8d0bb54e3131d06c/docs/VERIFICATION_REPORT.md
- License: https://github.com/wrong-nebula/forma/blob/c4d877535629972e64a7b13c8d0bb54e3131d06c/LICENSE
- Archive manifest: `storage/repositories/wrong-nebula/forma/versions/c4d877535629972e64a7b13c8d0bb54e3131d06c/manifest.json`
- Archive check: complete; 223 Git tree files, no LFS pointers or submodules.
- Checked: 2026-12-04.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:wrong-nebula/forma", "label": "Forma", "type": "project"},
    {"id": "language:forma-pipe", "label": "Forma-Pipe", "type": "domain_language"},
    {"id": "interface:mcp", "label": "MCP", "type": "integration"},
    {"id": "format:step", "label": "STEP faceted solid", "type": "output_format"},
    {"id": "license:gpl-3.0-or-later", "label": "GPL-3.0-or-later", "type": "license"}
  ],
  "edges": [
    {"source": "project:wrong-nebula/forma", "target": "language:forma-pipe", "relation": "README describes Forma-Pipe as the declarative modeling language", "status": "source_claim", "evidence": "https://github.com/wrong-nebula/forma/blob/c4d877535629972e64a7b13c8d0bb54e3131d06c/README.md"},
    {"source": "project:wrong-nebula/forma", "target": "interface:mcp", "relation": "README lists the forma-mcp server and its eval, inspect, tx and export tools", "status": "source_claim", "evidence": "https://github.com/wrong-nebula/forma/blob/c4d877535629972e64a7b13c8d0bb54e3131d06c/README.md"},
    {"source": "project:wrong-nebula/forma", "target": "format:step", "relation": "README describes STEP export as faceted planar-face geometry without analytic cylinders or NURBS", "status": "source_claim", "evidence": "https://github.com/wrong-nebula/forma/blob/c4d877535629972e64a7b13c8d0bb54e3131d06c/README.md"},
    {"source": "project:wrong-nebula/forma", "target": "license:gpl-3.0-or-later", "relation": "Fixed commit LICENSE contains GNU GPL version 3 or any later version", "status": "verified", "evidence": "https://github.com/wrong-nebula/forma/blob/c4d877535629972e64a7b13c8d0bb54e3131d06c/LICENSE"}
  ]
}
```
