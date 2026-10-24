---
type: github
status: processed
created: 2026-10-19
record_kind: knowledge_card
card_id: comfyui-drama3-t8
subcategory: AI 视频与动画制作
graph_include: true
summary: ComfyUI-Drama3-T8 将 Fish Audio DRAMA-3 接入 ComfyUI，提供语音克隆、多角色场景、15 个示例工作流及本地语音工作台。项目代码使用
  GPL-3.0；DRAMA 材料和权重另受 Fish Audio Community License 约束。固定版本代码已完整归档，未在本机运行。
key_points:
- README 自述提供 17 个 ComfyUI V3 原生节点、语音克隆、场景改稿、SRT、流式生成及 ASR/对齐工具。
- 安装要求 ComfyUI 0.40.0+、Python 3.10+；三个主要 DRAMA 文件合计约 41.18 GB，另有可选 ASR 模型。
- README 只验证 RTX 5090 Laptop 24 GB 显存与 64 GB 内存等指定组合；其他硬件未验证。
- 代码 GPL-3.0 不代表模型权重同许可；使用前须分别核对模型许可并取得声音克隆授权。
repositories:
- https://github.com/t8mars/comfyui-drama-3
archive_manifests:
- storage/repositories/t8mars/comfyui-drama-3/versions/f838deaee67f2bce467ce6a76e9b3dc3de615a86/manifest.json
discovery_urls:
- https://github.com/T8mars/Comfyui-Drama-3/tree/main
---

# ComfyUI-Drama3-T8：DRAMA-3 语音生成与本地工作台

## Overview

固定版本 README 将项目描述为 Fish Audio DRAMA-3 的 ComfyUI 原生节点和本地语音工作台。它面向参考音频驱动的语音克隆、多角色场景、文本/音频修改、长文本和流式生成；本卡内容来自仓库 README 自述，本次未安装或运行项目。

## Category

工具 / AI 视频与动画制作（语音生成工作流）

## Source

- Repository: https://github.com/t8mars/comfyui-drama-3
- Discovery URL: https://github.com/T8mars/Comfyui-Drama-3/tree/main
- Capture record: `tools/2026-10-19-143936-github-comfyui-drama-3.md`
- Archived code: `storage/repositories/t8mars/comfyui-drama-3/mirror.git`
- Captured commit: `f838deaee67f2bce467ce6a76e9b3dc3de615a86`
- README: https://github.com/t8mars/comfyui-drama-3/blob/f838deaee67f2bce467ce6a76e9b3dc3de615a86/README.zh-CN.md
- License: https://github.com/t8mars/comfyui-drama-3/blob/f838deaee67f2bce467ce6a76e9b3dc3de615a86/LICENSE
- Archive manifest: `storage/repositories/t8mars/comfyui-drama-3/versions/f838deaee67f2bce467ce6a76e9b3dc3de615a86/manifest.json`
- Checked: 2026-10-24; manifest reports complete with no warnings or submodules. The 16,770,130-byte mirror is below the 100,000,000-byte threshold and retains Git history.
- Access: fixed-commit README and code are locally archived; the model weights are hosted separately.

## Repository Description

README 自述项目提供 17 个 ComfyUI V3 节点和 15 个画布工作流，覆盖多参考音色克隆、最多 16 个角色编号、多角色场景、导演修改、局部编辑、长文、SRT、流式文本、Codec、转写与词级对齐。安装时需使用 ComfyUI 自己的 Python，要求 ComfyUI 0.40.0+、Python 3.10+；手动流程是克隆到 `ComfyUI/custom_nodes`、安装 `requirements.txt` 并运行 `install.py`。

README 要求 DRAMA FP8 权重（38.58 GB）、文本/控制头（1.03 GB）与 Codec（1.57 GB）配套使用，并从 Hugging Face 单独下载。可选工具包括 Qwen3-ASR、Qwen ForcedAligner 和 Confucius R2T2。工作台的 Windows 运行环境也由作者单独发布；Release 中的程序包不含模型权重和 Python 运行环境。

固定版本 README 报告在 Windows x64、RTX 5090 Laptop 24 GB 显存、64 GB 内存、Torch 2.8/CUDA 12.8 上验证。它说明 FP8 专家驻留系统内存，其他硬件组合尚未验证；转写可能需要人工校对。以上硬件与功能表现均为仓库自述。

## Verified Facts

- 固定归档 commit 为 `f838deaee67f2bce467ce6a76e9b3dc3de615a86`。源码镜像 16,770,130 字节，保留 Git 历史；manifest 为 `complete: true`、无警告、无子模块。
- README 声明项目代码为 GPL-3.0；DRAMA 材料和权重使用 Fish Audio Community License v1.0。Qwen、FireRedVAD 与 Confucius 等组件另有各自许可，不能由代码仓库许可概括。
- README 列明三个主要 DRAMA 文件的容量合计约 41.18 GB，未计可选 ASR/对齐模型及额外空间。
- 本次只归档并阅读源码与 README，未下载模型权重或运行推理；工作流测试、硬件支持与性能陈述未独立复核。

## Analysis

它把 DRAMA-3 的生成与场景编辑能力嵌入 ComfyUI，适合已有 ComfyUI 工作流的语音内容制作。主要部署门槛是约 41 GB 的主要模型文件、较高内存/显存要求和分开的模型许可。声音克隆涉及个人声音，应先取得本人授权并核对模型许可。

## Unknowns and Limits

- 本机环境兼容性、实际生成质量、速度和完整依赖安装结果均未验证。
- README 的硬件验证范围有限；不能据此推定其他显卡配置可运行。
- 模型权重在仓库之外，本次没有下载或检查权重文件及其具体使用条件。

## Relation To My Research

- 可与 [VoiceStudio](tools/voicestudio.md) 对照其本地语音克隆/设计工作流；这是主题关联，未核实两项目直接集成。

## Research Value and Risks

可作为 ComfyUI 内语音克隆、角色场景和音频编辑的实现参考。复用前应单独检查代码、权重和上游组件许可；克隆真实人物声音需取得授权。

## Next Action

- [ ] 如需本地使用，先核对 GPU、系统内存和模型许可，再按固定 README 安装。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:t8mars/comfyui-drama-3", "label": "ComfyUI-Drama3-T8", "type": "project"},
    {"id": "platform:comfyui", "label": "ComfyUI", "type": "platform"},
    {"id": "model:fishaudio/drama-3", "label": "Fish Audio DRAMA-3", "type": "model"},
    {"id": "feature:voice-cloning", "label": "语音克隆与多角色场景", "type": "feature"},
    {"id": "model:qwen3-asr", "label": "Qwen3-ASR", "type": "model"},
    {"id": "license:gpl-3.0", "label": "GPL-3.0 项目代码许可", "type": "license"},
    {"id": "license:fish-audio-community-v1", "label": "Fish Audio Community License v1.0", "type": "license"}
  ],
  "edges": [
    {"source": "project:t8mars/comfyui-drama-3", "target": "platform:comfyui", "relation": "README 描述 ComfyUI 原生节点", "status": "source_claim", "evidence": "https://github.com/t8mars/comfyui-drama-3/blob/f838deaee67f2bce467ce6a76e9b3dc3de615a86/README.zh-CN.md"},
    {"source": "project:t8mars/comfyui-drama-3", "target": "model:fishaudio/drama-3", "relation": "README 描述接入 DRAMA-3", "status": "source_claim", "evidence": "https://github.com/t8mars/comfyui-drama-3/blob/f838deaee67f2bce467ce6a76e9b3dc3de615a86/README.zh-CN.md"},
    {"source": "project:t8mars/comfyui-drama-3", "target": "feature:voice-cloning", "relation": "README 描述声音克隆和场景工作流", "status": "source_claim", "evidence": "https://github.com/t8mars/comfyui-drama-3/blob/f838deaee67f2bce467ce6a76e9b3dc3de615a86/README.zh-CN.md"},
    {"source": "project:t8mars/comfyui-drama-3", "target": "model:qwen3-asr", "relation": "README 描述本地转写集成", "status": "source_claim", "evidence": "https://github.com/t8mars/comfyui-drama-3/blob/f838deaee67f2bce467ce6a76e9b3dc3de615a86/README.zh-CN.md"},
    {"source": "project:t8mars/comfyui-drama-3", "target": "license:gpl-3.0", "relation": "README 声明项目代码许可", "status": "source_claim", "evidence": "https://github.com/t8mars/comfyui-drama-3/blob/f838deaee67f2bce467ce6a76e9b3dc3de615a86/README.zh-CN.md"},
    {"source": "model:fishaudio/drama-3", "target": "license:fish-audio-community-v1", "relation": "README 声明材料和权重许可", "status": "source_claim", "evidence": "https://github.com/t8mars/comfyui-drama-3/blob/f838deaee67f2bce467ce6a76e9b3dc3de615a86/README.zh-CN.md"}
  ]
}
```
