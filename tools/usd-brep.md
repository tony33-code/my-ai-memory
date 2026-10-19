---
type: github
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: usd-brep
subcategory: "开发与设计参考"
graph_include: true
summary: >-
  USD BRep 是 NVIDIA Omniverse 发布的 NURBS 边界表示几何库，README 提供构建和 Python GUI 示例，仓库 LICENSE 为 Apache-2.0。当前保存了固定版本源码，未进行本机编译或依赖许可审查。
key_points:
  - "项目为 C++/Python 几何工具，涉及 NURBS BRep 与 USD 构建入口。"
  - "固定 commit 的许可证文件为 Apache-2.0。"
  - "平台依赖、构建工具链及仓库中第三方素材许可需按实际用途确认。"
repositories:
- https://github.com/nvidia-omniverse/usd-brep
archive_manifests:
- storage/repositories/nvidia-omniverse/usd-brep/versions/c9c5979f04cea8c38213004d4f04df0dcfb40d05/manifest.json
discovery_urls:
- https://x.com/akionionio/status/2109905164723515469?s=46
---

# USD BRep

## Overview

USD BRep 是 NVIDIA Omniverse 发布的独立 NURBS 边界表示（BRep）几何库仓库。README 说明仓库含构建和 Python GUI 示例；许可证文件为 Apache-2.0。

## Category

通用软件 / CAD / 3D 几何工具

## Source

- Repository: https://github.com/nvidia-omniverse/usd-brep
- Discovery URL: https://x.com/akionionio/status/2109905164723515469?s=46
- Capture record: tools/2026-10-14-103500-x-akionionio-23515469.md
- Archived code snapshot: storage/repositories/NVIDIA-Omniverse/usd-brep/versions/c9c5979f04cea8c38213004d4f04df0dcfb40d05/source/usd-brep-c9c5979f04cea8c38213004d4f04df0dcfb40d05
- Source ZIP: storage/repositories/NVIDIA-Omniverse/usd-brep/versions/c9c5979f04cea8c38213004d4f04df0dcfb40d05/source.zip
- Captured commit: c9c5979f04cea8c38213004d4f04df0dcfb40d05
- Checked: 2026-10-16
- Access: 固定 commit 源码快照、README 和 LICENSE 已归档；未保存 Git 历史

## Repository Description

以下是固定 commit 的根 README 自述：[README](https://github.com/NVIDIA-Omniverse/usd-brep/blob/c9c5979f04cea8c38213004d4f04df0dcfb40d05/README.md)。

README 将该仓库描述为基于 NURBS 的 BRep 建模库，提供 C++/Python 相关代码，并说明使用 repo 工具与 Packman 获取 OpenUSD、Python、pybind11 和其他构建依赖。Windows 构建要求 Visual Studio C++ 工具链与 Windows SDK；Linux 需要 build-essential。README 说明 Git LFS 用于仓库中的大型测试/示例资产。

## Verified Facts

- 固定 commit 为 c9c5979f04cea8c38213004d4f04df0dcfb40d05。源码快照含 1,522 个文件、约 76 MB；未发现 .gitmodules 或 Git LFS 指针文件。此归档没有 Git 历史。
- 根 LICENSE 文件为 Apache License 2.0：[固定版本 LICENSE](https://github.com/NVIDIA-Omniverse/usd-brep/blob/c9c5979f04cea8c38213004d4f04df0dcfb40d05/LICENSE)。
- 原作者评论将 SMLIB 描述为包含 NURBS 曲面和实体操作的库，并将仓库许可证指出为 Apache-2.0；评论上下文保存在 storage/posts/x-2109905164723515469/comment-context.md。具体功能以仓库源文件和正式文档为准。

## Analysis

README 与 LICENSE 足以确认该仓库公开了 NURBS BRep 代码并附 Apache-2.0 许可；这不是对所有随仓库提供素材或依赖的许可审查。X 中关于建筑设计、AI 生成 CAD 草图和行业影响的内容属于作者判断，需通过具体工作流验证。

## Unknowns and Limits

- 没有运行依赖下载、编译、测试或 Python GUI。
- 源码快照没有历史、分支和 tags；Git LFS 相关示例文件虽未发现指针，但没有逐项进行运行时校验。
- 第三方依赖及测试资产需单独核对各自许可。

## Relation To My Research

- 与 USD、CAD 几何、NURBS 和 AI 辅助建模相关。

## Research Value and Risks

中高：有 C++/Python 几何内核及 USD 构建入口，可作为几何建模底层工具参考。应按自身平台核对构建工具链、依赖与素材许可。

## Next Action

- [ ] 若需使用，先在独立环境尝试 README 的预构建与最小 C++/Python 示例，核实版本和依赖。

## Comment Context

原帖作者的后续补充提供了功能概述和行业判断；已保存回复直链，见 storage/posts/x-2109905164723515469/comment-context.md。
