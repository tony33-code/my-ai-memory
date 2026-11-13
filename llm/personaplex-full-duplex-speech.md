---
type: github
status: processed
created: 2026-10-23
record_kind: knowledge_card
card_id: personaplex-full-duplex-speech
subcategory: 语音模型与对话系统
graph_include: true
summary: "PersonaPlex 是实时全双工语音对话模型，用文本提示设定角色、用音频条件控制声音；代码与模型权重适用不同许可。"
key_points:
- "仓库提供 Web UI 和离线推理示例；显存不足时可使用 CPU offload。"
- "代码为 MIT；权重另受 NVIDIA Open Model License 约束，下载前需在 Hugging Face 接受许可。"
repositories:
- https://github.com/nvidia/personaplex
archive_manifests:
- storage/repositories/nvidia/personaplex/versions/3428dfd95309a7f3c84fd93259ded0f810d1ff91/manifest.json
discovery_urls:
- https://github.com/NVIDIA/personaplex
---

# PersonaPlex：全双工语音对话与角色控制

## 项目要点

PersonaPlex 是实时全双工语音对话模型，目标是在用户说话时持续听取并生成语音回应，而不是等一句话结束后再走独立的识别和合成阶段。使用者提供文字角色设定和语音条件，模型输出带有指定角色与声音特征的对话音频；项目另提供本地 Web 服务和离线 WAV 示例。

PersonaPlex 可进行实时、全双工语音到语音对话：文本 role prompt 提供角色设定，音频条件提供语音特征；项目称训练混合了合成与真实对话，并基于 Moshi 架构和权重。[项目文档](https://github.com/nvidia/personaplex/blob/3428dfd95309a7f3c84fd93259ded0f810d1ff91/README.md#L1-L10)

README 的安装步骤是安装 Opus 开发库、安装 `moshi/` 包、接受 Hugging Face 上的 PersonaPlex 模型许可并配置 `HF_TOKEN`，然后运行带临时 SSL 证书的服务。显存不足时可尝试 `--cpu-offload`，但需要额外安装 accelerate。[项目文档](https://github.com/nvidia/personaplex/blob/3428dfd95309a7f3c84fd93259ded0f810d1ff91/README.md#L12-L52)

项目提供本地 Web UI 服务地址 `localhost:8998`，也提供离线输入 WAV 并输出 WAV/文本结果的示例。仓库 README 不足以确认指定硬件上的实时延迟、生成质量或显存需求，需按实际环境另行验证。[项目文档](https://github.com/nvidia/personaplex/blob/3428dfd95309a7f3c84fd93259ded0f810d1ff91/README.md#L56-L80)

## 核实结果

- 代码采用 MIT 许可，模型权重使用 NVIDIA Open Model 许可；获取权重前须在 Hugging Face 接受该许可。[项目文档](https://github.com/nvidia/personaplex/blob/3428dfd95309a7f3c84fd93259ded0f810d1ff91/README.md#L35-L40) [许可说明](https://github.com/nvidia/personaplex/blob/3428dfd95309a7f3c84fd93259ded0f810d1ff91/README.md#L138-L151)
- 所引用论文标题为 “PersonaPlex: Voice and Role Control for Full Duplex Conversational Speech Models”，链接由仓库 README 提供：https://arxiv.org/abs/2602.06053。

## 判断

PersonaPlex 面向实时语音交互，可以把说话风格或角色设定放进文本提示，同时通过语音样本控制输出声音。它适合探索语音助手、角色化语音对话和全双工交互；其部署门槛主要来自模型权重许可、GPU/显存与音频运行环境。仓库大小很小不代表模型权重也小，权重不在本次 Git 代码归档内。

## 限制

- 未在本机安装依赖、下载权重或运行推理；硬件要求和实际表现待核实。
- Hugging Face 权重许可与代码 MIT 许可不同，使用权重前需阅读许可全文并取得访问资格。
- 仓库未在 README 中给出通用硬件的延迟与显存基准。

## 相关项目

- 可与本库的本地语音生成、语音识别及 Agent 交互项目卡片关联；暂未补入未核实的项目关系。

## 采集记录

- `llm/2026-10-29-110858.md`

## 来源

- Repository: https://github.com/nvidia/personaplex
- Discovery URL: https://github.com/NVIDIA/personaplex
- Capture record: `llm/2026-10-23-090415.md`
- Archived code: `storage/repositories/nvidia/personaplex/mirror.git`
- Captured commit: `3428dfd95309a7f3c84fd93259ded0f810d1ff91`
- README: https://github.com/nvidia/personaplex/blob/3428dfd95309a7f3c84fd93259ded0f810d1ff91/README.md
- Paper: https://arxiv.org/abs/2602.06053
- Checked: 2026-10-23
- Access: 已访问
