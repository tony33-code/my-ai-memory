---
type: github
status: processed
created: 2026-10-21
record_kind: knowledge_card
card_id: solidcraft-cad
subcategory: 开发与设计参考
graph_include: true
summary: SolidCraft 是以 Rust 实现的参数化 3D CAD 项目，README 自述包含草图约束、特征时间线、装配、钣金、桌面/浏览器/CLI
  与 MCP 接口。源码按归档规则保留最新固定 commit 的完整代码树，但移除了历史；项目自述仍处于 early 阶段，本机未运行验证。
key_points:
- 归档 commit 为 55587f4ac46ded0411e7e77a91e27e0e760ab5c7；镜像初始为 180,646,510 字节，超过 100,000,000
  字节后压为仅含该 commit 的浅快照，代码树完整。
- README 自述支持草图与约束、参数化特征、装配、钣金及 STEP/IGES/3MF/STL/OBJ/glTF 等格式，并提供桌面、浏览器、headless
  CLI 和 MCP 入口。
- README 将项目定位为 early but usable for simple parts，并自述 76 个参考零件中 75 个指标匹配、另 1 个为已跟踪缺陷；此结果未独立复核。
- 固定版本包含 MIT 与 Apache-2.0 双许可证；本机未构建或运行。
repositories:
- https://github.com/tangency-labs/solidcraft
archive_manifests:
- storage/repositories/tangency-labs/solidcraft/versions/55587f4ac46ded0411e7e77a91e27e0e760ab5c7/manifest.json
discovery_urls:
- https://github.com/tangency-labs/solidcraft
---

# SolidCraft：Rust 参数化 3D CAD

## Overview

固定版本 README 将 SolidCraft 描述为以纯 Rust 实现的开源参数化 3D CAD 应用，支持草图、约束、参数化特征时间线，并称可在桌面、浏览器中使用，也可经 headless CLI 或内置 MCP 服务驱动。功能与成熟度描述均为 README 自述；本次没有安装或运行项目。

## Category

软件与开发工具 / 开发与设计参考

## Source

- Repository: https://github.com/tangency-labs/solidcraft
- Discovery URL: https://github.com/tangency-labs/solidcraft
- Capture record: `tools/2026-10-21-091532.md`
- Archived code: `storage/repositories/tangency-labs/solidcraft/mirror.git`
- Captured commit: `55587f4ac46ded0411e7e77a91e27e0e760ab5c7`
- README: https://github.com/tangency-labs/solidcraft/blob/55587f4ac46ded0411e7e77a91e27e0e760ab5c7/README.md
- MIT license: https://github.com/tangency-labs/solidcraft/blob/55587f4ac46ded0411e7e77a91e27e0e760ab5c7/LICENSE-MIT
- Apache license: https://github.com/tangency-labs/solidcraft/blob/55587f4ac46ded0411e7e77a91e27e0e760ab5c7/LICENSE-APACHE
- Archive manifest: `storage/repositories/tangency-labs/solidcraft/versions/55587f4ac46ded0411e7e77a91e27e0e760ab5c7/manifest.json`
- Checked: 2026-10-21; manifest reports a complete archive with no submodules and no LFS objects. The original mirror was 180,646,510 bytes, so only the latest fixed commit's shallow snapshot was retained; compacted mirror is 62,888,039 bytes. Git history was removed after code-tree validation.
- Access: archived commit README, license files and code tree are available; no build or runtime validation was performed.

## Repository Description

README 自述的建模能力包括草图与约束、拉伸/旋转/扫掠/放样、圆角/倒角/壳体、孔与螺纹、阵列/镜像、参数与配置、装配、运动研究、钣金和塑料外壳特征。它列出 STEP、IGES、3MF、STL、OBJ、glTF、URDF 及项目自身格式的导入或导出能力（具体格式支持以项目文档为准）。

README 还列出 Windows/macOS/Linux 安装包、浏览器版本和从源码构建方式；Rust 构建示例使用 `cargo run --release`。CLI 可运行 JSON 命令脚本，`solidcraft-cli mcp` 可启动 MCP 服务。仓库 README 将项目阶段称为 “early but usable for simple parts”，并自述 76 个公开参考零件中 75 个匹配解析值或 FreeCAD 计算指标，另一个对应已跟踪缺陷；这是项目自报结果，本次没有复算。

## Verified Facts

- 归档 commit 为 `55587f4ac46ded0411e7e77a91e27e0e760ab5c7`。归档 manifest 标记完整，未列出子模块或 LFS 对象。
- 镜像在压缩历史前为 180,646,510 字节，高于 100,000,000 字节策略门槛；校验后只保留固定 commit 的浅快照。压缩后的 mirror 为 62,888,039 字节，完整代码树仍在。
- 固定版本 README 列出 MIT OR Apache-2.0（由使用者择一）；仓库同时包含 `LICENSE-MIT` 和 `LICENSE-APACHE`。
- README 描述的功能、安装方式、格式支持、成熟度和参考零件结果均为仓库自述。本次只读取归档和文档，没有编译、运行或独立验证几何内核。

## Analysis

项目把参数化 CAD、浏览器和桌面界面以及 MCP/CLI 控制入口放在同一仓库，可能适合作为 AI Agent 调用建模软件的参考实现。由于该判断依据 README，且本次未运行项目，不能据此确认 MCP 交互质量、格式兼容性或几何内核的实际可靠性。

## Unknowns and Limits

- README 未给出跨平台构建和运行的独立验收结果；本次没有实测。
- 75/76 参考零件匹配结果是 README 自述，未检查测试定义、指标容差或当前 commit 的 CI 记录。
- 大于 100 MB 后归档策略移除了 Git 历史；本地仅保留 commit `55587f4ac46ded0411e7e77a91e27e0e760ab5c7` 的代码快照。
- Release 安装包、Issues、Wiki 和远端文档站未纳入源码归档范围。

## Relation To My Research

- 可作为参数化 3D CAD、MCP 工具接口及 AI Agent 驱动桌面设计软件的候选参考；需实际部署后再评估可用性。

## Research Value and Risks

参考价值中等。README 展示了明确的 CAD 功能范围和 MCP 入口，适合后续比较 Agent 与专业建模软件的交互方式。主要风险是项目自述仍处于早期阶段、核心几何能力尚未独立验证，以及本次归档不包含历史提交。

## Next Action

- [ ] 如需采用，先按固定 commit 构建 CLI/MCP，验证一个简单参数化零件及 STEP 导出，再检查模型重建和文件互操作结果。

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
