---
type: github
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: usd-brep
subcategory: "开发与设计参考"
graph_include: true
summary: "USD BRep 是 NVIDIA Omniverse 发布的 NURBS 边界表示几何库，提供 C++/Python 入口；许可为 Apache-2.0。尚未本机编译或审查依赖许可。"
key_points:
- "构建涉及 OpenUSD、Python 与 pybind11；Windows 还需 Visual Studio C++ 工具链和 Windows SDK。"
- "平台依赖和仓库中第三方素材的许可需按实际用途核对。"
repositories:
- https://github.com/nvidia-omniverse/usd-brep
archive_manifests:
- storage/repositories/nvidia-omniverse/usd-brep/versions/c9c5979f04cea8c38213004d4f04df0dcfb40d05/manifest.json
discovery_urls:
- https://x.com/akionionio/status/2109905164723515469?s=46
---

# USD BRep

## 项目要点

USD BRep 是围绕 OpenUSD 的 NURBS 边界表示建模库，为 C++/Python 工程提供以精确曲面和实体表达 CAD 几何的基础组件。开发者获取仓库及其构建依赖后，可在 USD 工作流中处理 BRep 几何；运行入口、平台依赖与资产要求见项目 README。

项目文档：[README](https://github.com/NVIDIA-Omniverse/usd-brep/blob/c9c5979f04cea8c38213004d4f04df0dcfb40d05/README.md)。

项目将该仓库描述为基于 NURBS 的 BRep 建模库，提供 C++/Python 相关代码，并说明使用 repo 工具与 Packman 获取 OpenUSD、Python、pybind11 和其他构建依赖。Windows 构建要求 Visual Studio C++ 工具链与 Windows SDK；Linux 需要 build-essential。项目要求 Git LFS 用于仓库中的大型测试/示例资产。

## 核实结果

- 根 LICENSE 文件为 Apache License 2.0：[固定版本 LICENSE](https://github.com/NVIDIA-Omniverse/usd-brep/blob/c9c5979f04cea8c38213004d4f04df0dcfb40d05/LICENSE)。
- 原作者评论将 SMLIB 描述为包含 NURBS 曲面和实体操作的库，并将仓库许可证指出为 Apache-2.0；评论上下文保存在 storage/posts/x-2109905164723515469/comment-context.md。具体功能以仓库源文件和正式文档为准。

## 判断

README 与 LICENSE 足以确认该仓库公开了 NURBS BRep 代码并附 Apache-2.0 许可；这不是对所有随仓库提供素材或依赖的许可审查。X 中关于建筑设计、AI 生成 CAD 草图和行业影响的内容属于作者判断，需通过具体工作流验证。

## 限制

- 没有运行依赖下载、编译、测试或 Python GUI。
- 源码快照没有历史、分支和 tags；Git LFS 相关示例文件虽未发现指针，但没有逐项进行运行时校验。
- 第三方依赖及测试资产需单独核对各自许可。

## 相关项目

- 与 USD、CAD 几何、NURBS 和 AI 辅助建模相关。

## 评论补充

原帖作者的后续补充提供了功能概述和行业判断；已保存回复直链，见 storage/posts/x-2109905164723515469/comment-context.md。

## 来源

- Repository: https://github.com/nvidia-omniverse/usd-brep
- Discovery URL: https://x.com/akionionio/status/2109905164723515469?s=46
- Capture record: tools/2026-10-14-103500-x-akionionio-23515469.md
- Archived code snapshot: storage/repositories/NVIDIA-Omniverse/usd-brep/versions/c9c5979f04cea8c38213004d4f04df0dcfb40d05/source/usd-brep-c9c5979f04cea8c38213004d4f04df0dcfb40d05
- Source ZIP: storage/repositories/NVIDIA-Omniverse/usd-brep/versions/c9c5979f04cea8c38213004d4f04df0dcfb40d05/source.zip
- Captured commit: c9c5979f04cea8c38213004d4f04df0dcfb40d05
- Checked: 2026-10-16
- Access: 固定 commit 源码快照、README 和 LICENSE 已归档；未保存 Git 历史
