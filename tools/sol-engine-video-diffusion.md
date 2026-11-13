---
type: github
status: processed
created: 2026-10-23
record_kind: knowledge_card
card_id: sol-engine-video-diffusion
subcategory: AI 视频与动画制作
graph_include: true
summary: "NVIDIA Sol-Engine 基于 SGLang multimodal_gen，面向高分辨率视频扩散推理；报告的性能取决于模型和硬件配置，尚未本机复现。"
key_points:
- "加速方法包括去噪步缓存、量化、DiT 内核融合、视频稀疏注意力和 token pruning。"
- "项目报告的 2×–3× 加速须在相同硬件拓扑、模型、分辨率、步数和计时口径下比较，未独立复现。"
repositories:
- https://github.com/nvlabs/sana
archive_manifests:
- storage/repositories/nvlabs/sana/versions/d73004463eb76a6a94ae46307cb4e4d20a13eb76/manifest.json
discovery_urls:
- https://github.com/NVlabs/Sana/tree/sol-engine
---

# NVIDIA Sol-Engine：视频扩散推理加速

## 项目要点

Sol-Engine 是面向视频扩散模型的推理加速研究与工具集合，目标是在保留生成质量的前提下减少去噪和视频 Transformer 的计算开销。它汇集缓存、量化、内核融合、稀疏注意力和 token pruning 等方法，并给出多个模型的性能示例；使用时需按模型、分辨率和硬件选择路径，不能直接套用单一速度数字。

加速方法包括去噪步缓存、量化、DiT 内核融合、视频稀疏注意力和 token pruning。性能示例覆盖 SANA-Video、Cosmos、LTX、Wan、HunyuanVideo、LingBot 和 MiniMax-H3；各数据使用不同模型、分辨率、GPU 数量和基线。MiniMax-H3 的结果针对 8×B200，不能直接作为其他设备的速度预期。[方法与性能报告](https://github.com/NVlabs/Sana/blob/d73004463eb76a6a94ae46307cb4e4d20a13eb76/README.md#L27-L72) [方法列表](https://github.com/NVlabs/Sana/blob/d73004463eb76a6a94ae46307cb4e4d20a13eb76/README.md#L73-L90)

复现流程需要配置 Conda、安装项目、调整 CUDA-JIT 并下载 Hugging Face 权重。项目还把更多后端和无需人在环中的 Agent 流程列为后续工作。[安装与计划](https://github.com/NVlabs/Sana/blob/d73004463eb76a6a94ae46307cb4e4d20a13eb76/README.md#L109-L143)

## 核实结果

- 代码采用 Apache-2.0；模型权重遵循各自许可，需逐个核对模型卡。[许可说明](https://github.com/NVlabs/Sana/blob/d73004463eb76a6a94ae46307cb4e4d20a13eb76/README.md#L172-L177)
- 项目报告的 2×–3× 框架级提升基于相同硬件拓扑、模型、分辨率、种子和步数下的暖启动端到端耗时；此处未独立复现。[基准说明](https://github.com/NVlabs/Sana/blob/d73004463eb76a6a94ae46307cb4e4d20a13eb76/README.md#L29-L34) [测试条件](https://github.com/NVlabs/Sana/blob/d73004463eb76a6a94ae46307cb4e4d20a13eb76/README.md#L71-L72)

## 判断

该仓库的主要价值是把多个模型的推理优化组合成可复用的工程栈，适合研究视频扩散中的缓存、稀疏注意力与内核融合如何协同工作。实际复现成本可能较高：模型权重较大，安装含 CUDA 与不同 GPU 后端适配，而且各模型的优化路径和性能数字不宜跨设备直接比较。

## 限制

- 未在本机创建环境、下载任何模型权重或运行基准。
- 速度提升尚未独立复核；对照时应固定硬件、精度、分辨率、步数和计时边界。

## 相关项目

- 可与本库的 Wan、LTX、视频生成和 ComfyUI 优化项目卡片建立关联；当前暂不写入未逐项核实的关系边。

## 来源

- Repository: https://github.com/NVlabs/Sana
- Discovery URL: https://github.com/NVlabs/Sana/tree/sol-engine
- Capture record: `tools/2026-10-22-213721.md`
- Archived code: `storage/repositories/nvlabs/sana/mirror.git`
- Captured branch commit: `d73004463eb76a6a94ae46307cb4e4d20a13eb76` (`sol-engine`)
- Archive mode: Git depth=1 shallow snapshot; retained mirror size 43,610,411 bytes
- README: https://github.com/NVlabs/Sana/blob/d73004463eb76a6a94ae46307cb4e4d20a13eb76/README.md
- Checked: 2026-10-23
- Access: 已访问
