---
type: github
status: processed
created: 2026-10-23
record_kind: knowledge_card
card_id: personaplex-full-duplex-speech
subcategory: 语音模型与对话系统
graph_include: true
summary: PersonaPlex 是一个实时全双工语音对话模型，通过文本角色提示与音频语音条件控制角色。代码采用 MIT 许可，模型权重使用 NVIDIA
  Open Model 许可并须在 Hugging Face 接受许可。
key_points:
- 支持实时全双工语音到语音对话，以文本提示设定角色、以音频条件控制声音。
- README 提供 Web UI 服务和离线推理示例；显存不足时可使用 CPU offload。
- 仓库代码为 MIT 许可，权重另受 NVIDIA Open Model 许可约束。
repositories:
- https://github.com/nvidia/personaplex
archive_manifests:
- storage/repositories/nvidia/personaplex/versions/3428dfd95309a7f3c84fd93259ded0f810d1ff91/manifest.json
discovery_urls:
- https://github.com/NVIDIA/personaplex
---

# PersonaPlex：全双工语音对话与角色控制

## Overview

PersonaPlex 是一个实时全双工 speech-to-speech 对话模型。README 描述其通过文本 role prompt 控制对话角色，并通过音频条件指定语音；项目基于 Moshi 架构和权重。

本文以固定 commit 的仓库 README 为主整理；性能和训练数据描述属于仓库自述。本机尚未下载模型或运行服务。

## Category

LLM 与语音对话模型；关联多模态生成和人机交互。

## Source

- Repository: https://github.com/nvidia/personaplex
- Discovery URL: https://github.com/NVIDIA/personaplex
- Capture record: `llm/2026-10-23-090415.md`
- Archived code: `storage/repositories/nvidia/personaplex/mirror.git`
- Captured commit: `3428dfd95309a7f3c84fd93259ded0f810d1ff91`
- README: https://github.com/nvidia/personaplex/blob/3428dfd95309a7f3c84fd93259ded0f810d1ff91/README.md
- Paper: https://arxiv.org/abs/2602.06053
- Checked: 2026-10-23
- Access: 已访问

## Repository Description

README 自述 PersonaPlex 可进行实时、全双工语音到语音对话：文本 role prompt 提供角色设定，音频条件提供语音特征；项目称训练混合了合成与真实对话，并基于 Moshi 架构和权重。[归档 README](https://github.com/nvidia/personaplex/blob/3428dfd95309a7f3c84fd93259ded0f810d1ff91/README.md#L1-L10)

README 的安装步骤是安装 Opus 开发库、安装 `moshi/` 包、接受 Hugging Face 上的 PersonaPlex 模型许可并配置 `HF_TOKEN`，然后运行带临时 SSL 证书的服务。显存不足时可尝试 `--cpu-offload`，但需要额外安装 accelerate。[归档 README](https://github.com/nvidia/personaplex/blob/3428dfd95309a7f3c84fd93259ded0f810d1ff91/README.md#L12-L52)

README 给出本地 Web UI 服务地址 `localhost:8998`，也提供离线输入 WAV 并输出 WAV/文本结果的示例。仓库 README 不足以确认指定硬件上的实时延迟、生成质量或显存需求，需按实际环境另行验证。[归档 README](https://github.com/nvidia/personaplex/blob/3428dfd95309a7f3c84fd93259ded0f810d1ff91/README.md#L56-L80)

## Verified Facts

- 归档固定 commit 为 `3428dfd95309a7f3c84fd93259ded0f810d1ff91`；主 README 与 `client/README.md` 已从该 commit 提取。
- 仓库 README 声明代码使用 MIT 许可，模型权重使用 NVIDIA Open Model 许可；获取权重前须在 Hugging Face 接受该许可。[归档 README](https://github.com/nvidia/personaplex/blob/3428dfd95309a7f3c84fd93259ded0f810d1ff91/README.md#L35-L40) [许可说明](https://github.com/nvidia/personaplex/blob/3428dfd95309a7f3c84fd93259ded0f810d1ff91/README.md#L138-L151)
- 所引用论文标题为 “PersonaPlex: Voice and Role Control for Full Duplex Conversational Speech Models”，链接由仓库 README 提供：https://arxiv.org/abs/2602.06053。

## Analysis

PersonaPlex 面向实时语音交互，可以把说话风格或角色设定放进文本提示，同时通过语音样本控制输出声音。它适合探索语音助手、角色化语音对话和全双工交互；其部署门槛主要来自模型权重许可、GPU/显存与音频运行环境。仓库大小很小不代表模型权重也小，权重不在本次 Git 代码归档内。

## Unknowns and Limits

- 未在本机安装依赖、下载权重或运行推理；硬件要求和实际表现待核实。
- Hugging Face 权重许可与代码 MIT 许可不同，使用权重前需阅读许可全文并取得访问资格。
- 仓库未在 README 中给出通用硬件的延迟与显存基准。

## Relation To My Research

- 可与本库的本地语音生成、语音识别及 Agent 交互项目卡片关联；暂未补入未核实的项目关系。

## Research Value and Risks

项目展示了将语音输入、语音输出和文本角色控制置于同一实时模型中的实现方向。评价其适用性时需分开核对代码许可、权重许可、硬件性能和对话质量；README 中的项目描述本身不是独立基准验证。

## Next Action

- [ ] 阅读论文并与其他全双工语音模型对照。
- [ ] 如需本机复现，先确认模型许可、显存和 Opus 依赖。


## Capture Provenance

- `llm/2026-10-29-110858.md`
