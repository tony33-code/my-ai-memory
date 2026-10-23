---
type: github
status: processed
created: 2026-10-23
record_kind: knowledge_card
card_id: sol-engine-video-diffusion
subcategory: AI 视频与动画制作
graph_include: true
summary: NVIDIA Sol-Engine 是基于 SGLang multimodal_gen 的高分辨率视频扩散推理代码库，组合缓存、量化、内核融合、稀疏注意力和
  token pruning 等加速方法。README 报告的速度数据依赖具体模型、分辨率与 GPU 配置，尚未在本机复现。
key_points:
- 用户收藏的是 Sana 仓库的 sol-engine 分支，本卡固定归档该分支 commit d73004463eb76a6a94ae46307cb4e4d20a13eb76。
- 仓库概述介绍面向多个生产模型的五类加速方法；各速度提升为 README 的硬件配置自述。
- GitHub 报告仓库约 175 MiB，按大仓库规则只保留该 commit 的 depth=1 快照；浅镜像为 43,610,411 字节，未发现 LFS 对象或子模块。
repositories:
- https://github.com/nvlabs/sana
archive_manifests:
- storage/repositories/nvlabs/sana/versions/d73004463eb76a6a94ae46307cb4e4d20a13eb76/manifest.json
discovery_urls:
- https://github.com/NVlabs/Sana/tree/sol-engine
---

# NVIDIA Sol-Engine：视频扩散推理加速

## Overview

Sol-Engine 是基于 SGLang `multimodal_gen` 运行时的高分辨率视频扩散推理代码库。README 将其描述为面向多个视频模型的统一优化框架，组合五类加速技术，并提供 agent-native 的环境创建、权重获取和推理工作流。

本卡归档的是用户链接中的 `sol-engine` 分支，而非默认分支。性能数字来自 README 自述，未在本机复现。

## Category

AI 视频生成与推理优化；关联高效扩散模型和 GPU 推理。

## Source

- Repository: https://github.com/NVlabs/Sana
- Discovery URL: https://github.com/NVlabs/Sana/tree/sol-engine
- Capture record: `tools/2026-10-22-213721.md`
- Archived code: `storage/repositories/nvlabs/sana/mirror.git`
- Captured branch commit: `d73004463eb76a6a94ae46307cb4e4d20a13eb76` (`sol-engine`)
- Archive mode: Git depth=1 shallow snapshot; retained mirror size 43,610,411 bytes
- README: https://github.com/NVlabs/Sana/blob/d73004463eb76a6a94ae46307cb4e4d20a13eb76/README.md
- Checked: 2026-10-23
- Access: 已访问

## Repository Description

README 自述 Sol-Engine 面向高分辨率视频扩散推理，基于 SGLang 的 `multimodal_gen` runtime，并以五类加速方法组成完整推理优化方案。五类方法分别是去噪步缓存、NVFP4 等量化、DiT 内核融合、视频稀疏注意力与 token pruning。[归档 README](https://github.com/NVlabs/Sana/blob/d73004463eb76a6a94ae46307cb4e4d20a13eb76/README.md#L27-L34) [方法列表](https://github.com/NVlabs/Sana/blob/d73004463eb76a6a94ae46307cb4e4d20a13eb76/README.md#L73-L90)

README 给出的模型与加速案例覆盖 SANA-Video、Cosmos、LTX、Wan、HunyuanVideo、LingBot 和 MiniMax-H3 等。README 报告的速度提升是在指定分辨率、步数、GPU 数量与对照基线上测得；例如其 MiniMax-H3 数据针对 8×B200 与特定分辨率和帧数，不能直接视作其他设备的预期速度。[归档 README](https://github.com/NVlabs/Sana/blob/d73004463eb76a6a94ae46307cb4e4d20a13eb76/README.md#L54-L72)

README 的 agent-native quick start 要求 Coding Agent 建立新环境、获取权重，并运行三种模型的 baseline 与 full-opt 配置；安装指向项目文档，包含 Conda 环境、editable install、CUDA-JIT 调整和 Hugging Face 模型下载。README 仍把更多后端及无需人在环中的 Agent 流程列为后续事项。[归档 README](https://github.com/NVlabs/Sana/blob/d73004463eb76a6a94ae46307cb4e4d20a13eb76/README.md#L109-L143)

## Verified Facts

- `sol-engine` 分支在归档时对应 commit `d73004463eb76a6a94ae46307cb4e4d20a13eb76`；固定 commit 的 Git 树和归档 README 已保存。
- 仓库报告约 174.7 MiB，故按大仓库规则只获取固定 commit 的 depth=1 快照。归档检查得到镜像 43,610,411 字节，包含 1 个 commit；未发现 Git LFS 对象或子模块，归档标记为完整。
- README 声明代码使用 Apache-2.0 许可；模型权重遵循各自上游许可，须逐个核对模型卡。[归档 README](https://github.com/NVlabs/Sana/blob/d73004463eb76a6a94ae46307cb4e4d20a13eb76/README.md#L172-L177)
- README 列出的 2×–3× 框架级提升及单模型结果均为项目报告，仓库明确按相同硬件拓扑、模型、分辨率、种子和步数比较暖启动端到端耗时。[基准说明](https://github.com/NVlabs/Sana/blob/d73004463eb76a6a94ae46307cb4e4d20a13eb76/README.md#L29-L34) [测试条件](https://github.com/NVlabs/Sana/blob/d73004463eb76a6a94ae46307cb4e4d20a13eb76/README.md#L71-L72)

## Analysis

该仓库的主要价值是把多个模型的推理优化组合成可复用的工程栈，适合研究视频扩散中的缓存、稀疏注意力与内核融合如何协同工作。实际复现成本可能较高：模型权重较大，安装含 CUDA 与不同 GPU 后端适配，而且各模型的优化路径和性能数字不宜跨设备直接比较。

## Unknowns and Limits

- 未在本机创建环境、下载任何模型权重或运行基准。
- README 声称的速度提升尚未独立复核；应按相同硬件、精度、分辨率、步数和计时边界进行对照。
- 本次代码浅快照不含 Git 历史；固定 commit 的完整树、README、LFS 和子模块状态已按归档流程核验。

## Relation To My Research

- 可与本库的 Wan、LTX、视频生成和 ComfyUI 优化项目卡片建立关联；当前暂不写入未逐项核实的关系边。

## Research Value and Risks

适合用来筛选视频扩散推理优化方法和寻找硬件专项实现。需要先确认目标模型、GPU 架构、CUDA/PyTorch 组合和权重许可；README 的峰值或设备专用结果不能直接推导为用户设备上的收益。

## Next Action

- [ ] 按当前 GPU 与目标模型阅读对应安装、pipeline 和加速方法文档。
- [ ] 如需实测，固定模型、输入、分辨率、步数、精度和 GPU 拓扑，分别测 baseline 与 full-opt。
