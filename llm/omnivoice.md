---
type: github
status: processed
created: 2026-10-22
record_kind: knowledge_card
card_id: omnivoice
subcategory: 语音合成模型
graph_include: true
summary: "k2-fsa/OmniVoice 是多语言零样本文本转语音项目，提供参考音频克隆、属性提示语音设计、Python/API、CLI、Web Demo 与批量推理入口。模型权重需从仓库外获取，尚未本机运行。"
key_points:
- "项目支持 600 多种语言；语音设计主要使用中英文数据训练，低资源语言效果可能不稳定。"
- "FlashInfer 的 H100 批量推理提速数据为项目基准报告，未独立复现。"
- "模型权重有独立许可；声音克隆需遵守授权要求。"
repositories:
- https://github.com/k2-fsa/omnivoice
archive_manifests:
- storage/repositories/k2-fsa/omnivoice/versions/08be0b4ccbac3e13e374e86fbfead4b4cac343e2/manifest.json
discovery_urls:
- https://github.com/k2-fsa/OmniVoice
---

# OmniVoice：多语言零样本语音合成

## 项目要点

OmniVoice 是面向多语言文本转语音的模型项目，同时提供参考音频克隆、描述式声音设计和发音控制。它既可用单条 API 生成语音，也提供 Web Demo 与批量推理入口；使用者输入文本，按需要附上参考音频或声音条件，输出音频文件或流式结果。

项目包含 600+ 语言支持、语音克隆、语音设计、非语言符号和拼音/音素发音控制。提供 Python API、`omnivoice-demo` 交互式 Web UI、单条推理与多 GPU 批量推理 CLI；示例从 Hugging Face 模型 ID `k2-fsa/OmniVoice` 加载预训练权重。项目将克隆模式称为最稳定模式，并说明语音设计主要用中英文数据训练，在低资源语言或边缘情况可能不稳定。

README 另报告 FlashInfer 在 H100 上的批量测试，相较基线提速约 2.0–2.6 倍；该数字来自项目提供的测试配置和结果，没有在本机独立复现。仓库引用论文 arXiv:2604.00688，并提供数据准备、训练、评估和微调示例。固定版本根目录 `LICENSE` 文本为 Apache License 2.0；模型权重由外部模型页提供，权重许可应单独核对。

## 核实结果

- 固定版本文档 提供 pip/uv 安装说明、Python API、三个 CLI 入口和训练/评估示例；预训练模型 ID 为 `k2-fsa/OmniVoice`。
- 固定版本根目录 `LICENSE` 文本为 Apache License 2.0。仓库内代码许可不自动决定外部模型权重许可。
- 600+ 语言支持和 FlashInfer 性能数据；本次没有下载权重、检查外部模型页或独立评测。
- 仓库明确禁止未经授权的声音克隆、冒充和诈骗等用途。

## 判断

项目把大规模多语言 TTS、声音克隆和声音属性设计整合在同一 API 与 CLI 中，适合做多语言语音生成研究或工具链比较。实际部署需下载仓库之外的模型权重，且语音设计在非中英文与低资源语言上的稳定性存在 README 所述限制。克隆或模拟真实人物声音前应取得明确授权。

## 限制

- 未下载权重、安装依赖或运行模型，显存需求、推理速度与生成质量未在当前机器验证。
- 600+ 语言覆盖和 H100 加速结果为仓库自述，未独立复现。
- 模型权重页及其具体许可未在本次检查；部署前需单独核对。

## 相关项目

- [VoiceStudio](../tools/voicestudio.md) 将 OmniVoice 列为默认引擎之一；这一集成关系来自其文档，尚未实际运行验证。
- 另见 [MegaTTS 3](megatts3.md)，同属语音合成/声音克隆项目，二者没有已核实的直接依赖关系。

## 来源

- Repository: https://github.com/k2-fsa/omnivoice
- Discovery URL: https://github.com/k2-fsa/OmniVoice
- Capture record: `llm/2026-10-22-091337.md`
- Archived code: `storage/repositories/k2-fsa/omnivoice/mirror.git`
- Captured commit: `08be0b4ccbac3e13e374e86fbfead4b4cac343e2`
- README: https://github.com/k2-fsa/omnivoice/blob/08be0b4ccbac3e13e374e86fbfead4b4cac343e2/README.md
- License: https://github.com/k2-fsa/omnivoice/blob/08be0b4ccbac3e13e374e86fbfead4b4cac343e2/LICENSE
- Archive manifest: `storage/repositories/k2-fsa/omnivoice/versions/08be0b4ccbac3e13e374e86fbfead4b4cac343e2/manifest.json`
- Checked: 2026-10-24; manifest reports complete with no warnings or submodules. The 7,043,687-byte mirror is below the 100,000,000-byte threshold and retains Git history.
- Access: fixed-commit README and source are locally archived; README examples fetch the model by its separate Hugging Face model ID.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:k2-fsa/omnivoice", "label": "OmniVoice", "type": "project"},
    {"id": "task:text-to-speech", "label": "文本转语音", "type": "task"},
    {"id": "feature:voice-cloning", "label": "参考音频语音克隆", "type": "feature"},
    {"id": "feature:voice-design", "label": "属性提示语音设计", "type": "feature"},
    {"id": "claim:600-languages", "label": "README 自述 600+ 语言", "type": "claim"},
    {"id": "project:debpalash/voicestudio", "label": "VoiceStudio", "type": "project"},
    {"id": "license:apache-2.0", "label": "Apache License 2.0", "type": "license"}
  ],
  "edges": [
    {"source": "project:k2-fsa/omnivoice", "target": "task:text-to-speech", "relation": "README 描述多语言零样本 TTS", "status": "source_claim", "evidence": "https://github.com/k2-fsa/omnivoice/blob/08be0b4ccbac3e13e374e86fbfead4b4cac343e2/README.md"},
    {"source": "project:k2-fsa/omnivoice", "target": "feature:voice-cloning", "relation": "README 描述参考音频克隆", "status": "source_claim", "evidence": "https://github.com/k2-fsa/omnivoice/blob/08be0b4ccbac3e13e374e86fbfead4b4cac343e2/README.md"},
    {"source": "project:k2-fsa/omnivoice", "target": "feature:voice-design", "relation": "README 描述属性提示语音设计", "status": "source_claim", "evidence": "https://github.com/k2-fsa/omnivoice/blob/08be0b4ccbac3e13e374e86fbfead4b4cac343e2/README.md"},
    {"source": "project:k2-fsa/omnivoice", "target": "claim:600-languages", "relation": "README 自述语言覆盖范围", "status": "source_claim", "evidence": "https://github.com/k2-fsa/omnivoice/blob/08be0b4ccbac3e13e374e86fbfead4b4cac343e2/README.md"},
    {"source": "project:debpalash/voicestudio", "target": "project:k2-fsa/omnivoice", "relation": "VoiceStudio README 将 OmniVoice 列作默认引擎之一", "status": "source_claim", "evidence": "https://github.com/debpalash/VoiceStudio/blob/d819ff54d93017bf4a5b34b605833162163c9e3c/README_CN.md"},
    {"source": "project:k2-fsa/omnivoice", "target": "license:apache-2.0", "relation": "固定版本 LICENSE 文件声明仓库代码许可", "status": "source_claim", "evidence": "https://github.com/k2-fsa/omnivoice/blob/08be0b4ccbac3e13e374e86fbfead4b4cac343e2/LICENSE"}
  ]
}
```
