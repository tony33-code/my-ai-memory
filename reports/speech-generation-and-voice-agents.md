---
record_kind: topic_summary
reader_include: true
checked: 2026-11-30
summary: >-
  比较文本转语音、声音克隆、语音设计、全双工对话和桌面配音工具的工作位置与依赖。
related_cards:
  - llm/breeze-tts-2.md
  - llm/megatts3.md
  - llm/omnivoice.md
  - llm/personaplex-full-duplex-speech.md
  - tools/comfyui-drama3-t8.md
  - tools/voicestudio.md
---

# 语音生成与实时语音交互

语音项目可分为“给文本生成音频”“用参考声音控制音色”和“边听边说的对话模型”。先确定输入、输出和是否需要实时交互，再核对模型权重、推理框架和许可；桌面应用与底层模型并非同一层。

| 方向 | 资料 | 适合比较的能力 |
| --- | --- | --- |
| 中英 TTS、参考音色和声音设计 | [Breeze TTS 2](../llm/breeze-tts-2.md)、[MegaTTS 3](../llm/megatts3.md) | 语言、音色控制、外部权重和说话人特征准备 |
| 多语言 TTS 与发音控制 | [OmniVoice](../llm/omnivoice.md) | 参考音频、描述式声音设计、音素/拼音控制及批量入口 |
| 全双工语音对话 | [PersonaPlex](../llm/personaplex-full-duplex-speech.md) | 角色文本与音频条件、实时听说链路和本地服务要求 |
| 创作工作台与配音流程 | [VoiceStudio](../tools/voicestudio.md)、[ComfyUI-Drama3-T8](../tools/comfyui-drama3-t8.md) | 转录、克隆、视频配音和工作流接入；代码与模型许可需分别核对 |

如果要克隆真实人物声音，应先确认声音样本和目标用途已获授权；评估时同时检查音质、发音、延迟和长文本稳定性。仓库示例或演示音频不能替代目标语言和目标设备上的测试。

**证据范围**　2026-11-30 核对上述六张正式卡片及固定版本文档。仓库特性和模型效果按来源说明；本机未下载权重或进行语音质量测评。
