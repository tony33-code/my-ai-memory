---
type: web
status: processed
created: 2026-11-15
record_kind: knowledge_card
card_id: qwen3-8-27b-gguf
subcategory: 视觉语言模型
graph_include: true
summary: Unsloth 的 Qwen3.8-27B-GGUF 仓库提供多种量化文件与 llama.cpp/Ollama 使用入口；模型卡声明支持图像、视频输入和
  262,144 token 原生上下文。
key_points:
- 模型卡称其为 27B dense vision-language 模型，原生上下文为 262,144 token，RoPE scaling 可扩展至 1M。
- 仓库列出 Q4、Q8 和 BF16 等 GGUF 文件；下载前需按量化版本与硬件估算存储和内存。
- 模型卡元数据标注 Apache-2.0；本次只归档页面 HTML/文本，没有下载权重或测本地推理。
archive_manifests:
- storage/web/web-bb6e58f548947f8de299/fa74c773d210e111/manifest.json
repositories: []
discovery_urls:
- https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
---

# Qwen3.8-27B-GGUF

## 主要发现

Unsloth 的模型仓库提供 Qwen3.8-27B 的 GGUF 权重变体，并给出 llama.cpp 和 Ollama 的使用示例。模型卡将其描述为 27B dense vision-language 模型，支持图像与视频理解；标注原生上下文长度为 262,144 token，并说明可通过 RoPE scaling 扩展到 1M。[固定 revision 模型卡](https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/blob/4af51b3542f775b0a8e4b310bfb3f17e01c306c9/README.md)

仓库文件列表包含 Q4_K_M、Q4_0、Q8_0 等量化版本及 BF16 分片；具体下载和推理资源需求取决于所选变体、上下文长度和运行环境。该 revision 的模型卡元数据标注 Apache-2.0。

## 证据与限制

上述能力、上下文长度和运行示例来自模型卡与仓库元数据，尚未独立评测。本次归档页面 HTML 与提取文本，未下载模型权重，也未进行本地推理。

## 来源

- URL: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Publisher: Hugging Face model repository; publisher: Unsloth
- Capture record: `llm/2026-11-14-223803.md`
- Revision: `4af51b3542f775b0a8e4b310bfb3f17e01c306c9`
- Archive manifest: `storage/web/web-bb6e58f548947f8de299/fa74c773d210e111/manifest.json`
- Checked: 2026-11-15

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "model:unsloth/qwen3.8-27b", "label": "Qwen3.8-27B", "type": "model"},
    {"id": "format:gguf", "label": "GGUF", "type": "format"},
    {"id": "concept:vision-language-model", "label": "视觉语言模型", "type": "concept"}
  ],
  "edges": [
    {"source": "model:unsloth/qwen3.8-27b", "target": "format:gguf", "relation": "以 GGUF 量化变体发布", "status": "source_claim", "evidence": "https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/tree/4af51b3542f775b0a8e4b310bfb3f17e01c306c9"},
    {"source": "model:unsloth/qwen3.8-27b", "target": "concept:vision-language-model", "relation": "模型卡描述为视觉语言模型", "status": "source_claim", "evidence": "https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/blob/4af51b3542f775b0a8e4b310bfb3f17e01c306c9/README.md"}
  ]
}
```
