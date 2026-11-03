---
type: github
status: processed
created: 2026-10-19
record_kind: knowledge_card
card_id: comfyui-drama3-t8
subcategory: AI 视频与动画制作
graph_include: true
summary: "ComfyUI-Drama3-T8 将 Fish Audio DRAMA-3 接入 ComfyUI，提供语音工作流和本地创作节点。代码为 GPL-3.0，模型材料另受 Fish Audio Community License 约束；本机未运行。"
key_points:
- "包含 17 个 ComfyUI V3 节点、15 个工作流，覆盖多角色语音、改稿、SRT、流式生成及 ASR/对齐。"
- "要求 ComfyUI 0.40.0+ 与 Python 3.10+；三个主要 DRAMA 文件合计约 41.18 GB，另有可选 ASR 模型。"
- "项目只在 RTX 5090 Laptop、24 GB 显存和 64 GB 内存等指定环境验证，其他硬件未验证。"
- "模型许可不同于代码许可；使用声音克隆前需核对模型条款并取得授权。"
repositories:
- https://github.com/t8mars/comfyui-drama-3
archive_manifests:
- storage/repositories/t8mars/comfyui-drama-3/versions/f838deaee67f2bce467ce6a76e9b3dc3de615a86/manifest.json
discovery_urls:
- https://github.com/T8mars/Comfyui-Drama-3/tree/main
---

# ComfyUI-Drama3-T8：DRAMA-3 语音生成与本地工作台

## 项目要点

ComfyUI-Drama3-T8 把 Fish Audio DRAMA-3 语音生成能力接入 ComfyUI，供用户把文本/声音生成节点放进可视化工作流。它适合在已有 ComfyUI 流程中组合语音生成与其他节点；使用者需安装自定义节点、配置依赖并取得模型文件，运行要求见下文。

手动安装需将仓库放入 `ComfyUI/custom_nodes`，使用 ComfyUI 自带的 Python 安装依赖并运行 `install.py`。作者另行发布 Windows 运行环境；Release 程序包不包含模型权重或 Python 环境。可选组件包括 Qwen3-ASR、Qwen ForcedAligner 和 Confucius R2T2。

## 判断

适合已有 ComfyUI 工作流、能自行管理大体积模型文件的多角色语音制作。声音克隆前需取得本人授权，并分别核对代码、模型和组件许可。

## 限制

- 本机未安装或运行；实际生成质量、速度及完整依赖兼容性尚未验证。
- 权重需另行下载；本机未核对模型文件及其实际使用条件。

## 相关项目

- 可与 [VoiceStudio](tools/voicestudio.md) 对照其本地语音克隆/设计工作流；这是主题关联，未核实两项目直接集成。

## 来源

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
