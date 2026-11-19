---
type: web
status: processed
created: 2026-11-19
record_kind: knowledge_card
card_id: smolvlm2-256m-video-instruct
subcategory: 视觉语言模型
graph_include: true
summary: 256M 级轻量视觉语言模型，可根据图像、视频与文本输入生成文本回答，不用于生成图像或视频。
key_points:
- Hugging Face 模型卡声明视频推理约需 1.38 GB GPU 显存；实际需求取决于运行环境和推理设置。
- 视频推理示例要求安装 decord；模型卡给出 Transformers 加载和输入模板。
- 权重采用 Apache-2.0；本次只归档模型卡，没有下载或运行权重。
archive_manifests:
- storage/web/web-6df78cbff478a3d23d3b/8ca2b48e1d8ab755/manifest.json
discovery_urls:
- https://huggingface.co/HuggingFaceTB/SmolVLM2-256M-Video-Instruct
repositories: []
---

# SmolVLM2-256M-Video-Instruct

## 主要发现

Hugging Face 模型卡将该模型描述为轻量多模态模型，可接收图像、视频和文本并生成文本，用于视频描述、视觉问答、图像文字识别等；不支持生成图像或视频。模型基于 Idefics3，采用 SmolLM2 文本解码器，权重声明 Apache-2.0。以上为模型发布方说明，见[官方模型卡](https://huggingface.co/HuggingFaceTB/SmolVLM2-256M-Video-Instruct)。

模型卡给出的 256M 变体基准为 Video-MME 33.7、MLVU 40.6、MVBench 32.7，并称视频推理约需 1.38 GB GPU 显存。指标与显存均为发布方报告，页面未在本次任务中复现。Transformers 视频示例需要 decord；模型卡也提供 pipeline 和本地模型加载示例。

## 证据与限制

该卡片归档的是 Hugging Face 模型说明页面，不包含模型权重；本次没有下载权重或验证 AMD/ROCm、CPU、vLLM、SGLang 的实际推理。模型卡提示输出可能不准确，不适用于高风险或影响个人权益的决策。

## 来源

- URL: https://huggingface.co/HuggingFaceTB/SmolVLM2-256M-Video-Instruct
- Publisher: Hugging Face
- Capture record: llm/2026-11-18-152550.md
- Archived page: storage/web/web-6df78cbff478a3d23d3b/8ca2b48e1d8ab755/content.md
- Archive manifest: storage/web/web-6df78cbff478a3d23d3b/8ca2b48e1d8ab755/manifest.json
- Checked: 2026-11-19

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "model:smolvlm2-256m-video-instruct", "label": "SmolVLM2-256M-Video-Instruct", "type": "model"},
    {"id": "framework:transformers", "label": "Transformers", "type": "framework"},
    {"id": "task:video-understanding", "label": "视频理解", "type": "task"}
  ],
  "edges": [
    {"source": "model:smolvlm2-256m-video-instruct", "target": "framework:transformers", "relation": "官方模型卡提供 Transformers 推理示例", "status": "source_claim", "evidence": "https://huggingface.co/HuggingFaceTB/SmolVLM2-256M-Video-Instruct"},
    {"source": "model:smolvlm2-256m-video-instruct", "target": "task:video-understanding", "relation": "可接收视频与文本并生成描述或回答", "status": "source_claim", "evidence": "https://huggingface.co/HuggingFaceTB/SmolVLM2-256M-Video-Instruct"}
  ]
}
```
