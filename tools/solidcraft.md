---
type: github
status: processed
created: 2026-10-21
record_kind: knowledge_card
card_id: solidcraft-cad
subcategory: 开发与设计参考
graph_include: true
summary: SolidCraft 是以 Rust 开发的参数化 3D CAD 项目，当前仍处早期阶段；本机未构建或运行。
key_points:
  - 提供桌面、浏览器、CLI 和 MCP 入口；建模涵盖草图约束、装配、钣金与多种 CAD 格式。
  - 项目报告 76 个参考零件中 75 个指标匹配；结果未独立复核，项目称适用于简单零件。
  - 固定版本采用 MIT 或 Apache-2.0 许可。

repositories:
- https://github.com/tangency-labs/solidcraft
archive_manifests:
- storage/repositories/tangency-labs/solidcraft/versions/55587f4ac46ded0411e7e77a91e27e0e760ab5c7/manifest.json
discovery_urls:
- https://github.com/tangency-labs/solidcraft
---

# SolidCraft：Rust 参数化 3D CAD

## 项目要点

SolidCraft 是参数化 3D CAD 工具，面向需要从草图和尺寸约束逐步构建可制造零件的工程设计工作。它覆盖草图、实体特征、阵列/镜像、装配、运动研究、钣金和塑料件，并可用 GUI、CLI 或 MCP 操作；输入是草图/参数与建模命令，结果是可编辑模型及导出文件。

项目的建模能力包括草图与约束、拉伸/旋转/扫掠/放样、圆角/倒角/壳体、孔与螺纹、阵列/镜像、参数与配置、装配、运动研究、钣金和塑料外壳特征。它列出 STEP、IGES、3MF、STL、OBJ、glTF、URDF 及项目自身格式的导入或导出能力（具体格式支持以项目文档为准）。

支持 Windows/macOS/Linux 安装包、浏览器版本和源码构建；Rust 构建示例使用 `cargo run --release`。CLI 可运行 JSON 命令脚本，`solidcraft-cli mcp` 可启动 MCP 服务。项目将当前阶段标为 “early but usable for simple parts”，并报告 76 个公开参考零件中有 75 个匹配解析值或 FreeCAD 计算指标，另一个对应已跟踪缺陷；该结果未独立复算。

## 核实结果


- 许可为 MIT OR Apache-2.0（由使用者择一）；仓库同时包含 `LICENSE-MIT` 和 `LICENSE-APACHE`。
- 项目的功能、安装方式、格式支持、成熟度和参考零件结果均为仓库自述。本次只读取归档和文档，没有编译、运行或独立验证几何内核。

## 判断

项目把参数化 CAD、浏览器和桌面界面以及 MCP/CLI 控制入口放在同一仓库，可能适合作为 AI Agent 调用建模软件的参考实现。由于该判断依据 README，且本次未运行项目，不能据此确认 MCP 交互质量、格式兼容性或几何内核的实际可靠性。

## 限制

- README 未给出跨平台构建和运行的独立验收结果；本次没有实测。
- 项目报告 75/76 个参考零件匹配成功；测试定义、指标容差和当前提交的 CI 记录未核查。

- Release 安装包、Issues、Wiki 和远端文档站未纳入源码归档范围。

## 相关项目

- 可作为参数化 3D CAD、MCP 工具接口及 AI Agent 驱动桌面设计软件的候选参考；需实际部署后再评估可用性。

## 来源

- Repository: https://github.com/tangency-labs/solidcraft
- Discovery URL: https://github.com/tangency-labs/solidcraft
- Capture records: `tools/2026-10-21-091532.md`; `tools/2026-11-11-231958.md`
- Archived code: `storage/repositories/tangency-labs/solidcraft/mirror.git`
- Captured commit: `55587f4ac46ded0411e7e77a91e27e0e760ab5c7`
- README: https://github.com/tangency-labs/solidcraft/blob/55587f4ac46ded0411e7e77a91e27e0e760ab5c7/README.md
- MIT license: https://github.com/tangency-labs/solidcraft/blob/55587f4ac46ded0411e7e77a91e27e0e760ab5c7/LICENSE-MIT
- Apache license: https://github.com/tangency-labs/solidcraft/blob/55587f4ac46ded0411e7e77a91e27e0e760ab5c7/LICENSE-APACHE
- Archive manifest: `storage/repositories/tangency-labs/solidcraft/versions/55587f4ac46ded0411e7e77a91e27e0e760ab5c7/manifest.json`
- Checked: 2026-10-21; manifest reports a complete archive with no submodules and no LFS objects. The original mirror was 180,646,510 bytes, so only the latest fixed commit's shallow snapshot was retained; compacted mirror is 62,888,039 bytes. Git history was removed after code-tree validation.
- Access: archived commit README, license files and code tree are available; no build or runtime validation was performed.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:tangency-labs/solidcraft", "label": "SolidCraft", "type": "project"},
    {"id": "concept:parametric-3d-cad", "label": "参数化 3D CAD", "type": "concept"},
    {"id": "feature:solidcraft-mcp-cli", "label": "CLI 与 MCP 建模接口", "type": "feature"},
    {"id": "license:mit-or-apache-2", "label": "MIT 或 Apache-2.0", "type": "license"}
  ],
  "edges": [
    {"source": "project:tangency-labs/solidcraft", "target": "concept:parametric-3d-cad", "relation": "README 将 SolidCraft 描述为包含草图约束和参数化特征时间线的 3D CAD 应用", "status": "source_claim", "evidence": "https://github.com/tangency-labs/solidcraft/blob/55587f4ac46ded0411e7e77a91e27e0e760ab5c7/README.md"},
    {"source": "project:tangency-labs/solidcraft", "target": "feature:solidcraft-mcp-cli", "relation": "README 自述提供 headless CLI 与 MCP 服务入口", "status": "source_claim", "evidence": "https://github.com/tangency-labs/solidcraft/blob/55587f4ac46ded0411e7e77a91e27e0e760ab5c7/README.md"},
    {"source": "project:tangency-labs/solidcraft", "target": "license:mit-or-apache-2", "relation": "固定版本 README 声明可选择 MIT 或 Apache-2.0，归档中含两份许可证文本", "status": "verified", "evidence": "https://github.com/tangency-labs/solidcraft/blob/55587f4ac46ded0411e7e77a91e27e0e760ab5c7/LICENSE-MIT; https://github.com/tangency-labs/solidcraft/blob/55587f4ac46ded0411e7e77a91e27e0e760ab5c7/LICENSE-APACHE"}
  ]
}
```
