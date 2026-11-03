---
type: web
status: processed
created: 2026-10-28
record_kind: knowledge_card
card_id: liquidai-lfm3-collection
subcategory: 模型发布与版本集合
graph_include: true
summary: LiquidAI 官方 Hugging Face 集合页列出 LFM3 基础/后训练模型及文本、视觉语言、音频和 Omni 变体。
key_points:
- 2026-10-28 归档的集合页列出 7 个模型条目及各自任务标签。
- 同页还列出部分 GGUF、ONNX、MLX、FP8 和 NVFP4 版本链接。
- 模型能力和性能未通过模型卡或推理复测；集合页抓取不包含模型权重。
archive_manifests:
- storage/web/web-56ca43a9b1429bda4c92/0e2b4a9c6e92f5e7/manifest.json
repositories: []
discovery_urls:
- https://huggingface.co/collections/LiquidAI/lfm3
---

# LiquidAI LFM3 Hugging Face 模型集合

## 内容

这是 LiquidAI 发布在 Hugging Face 的 LFM3 模型索引页，作用是按任务类型集中查看基础模型、后训练模型和视觉/音频/Omni 变体，并跳转到各自权重与模型说明。使用时先按目标任务选模型条目，再核对对应模型卡和格式；集合页本身不包含权重或推理程序。

集合页自述为 LFM3 基础模型和后训练模型集合，并链接 LiquidAI 的 LFM3 介绍文章。2026-10-28 页面列出以下七个条目：

| Hugging Face 仓库 | 页面任务标签 |
|---|---|
| LiquidAI/LFM3-1.7B-Base | Text Generation |
| LiquidAI/LFM3-1.7B | Text Generation |
| LiquidAI/LFM3-VL-2B | Image-Text-to-Text |
| LiquidAI/LFM3-Audio-2B | Any-to-Any |
| LiquidAI/LFM3-Omni-2B | Any-to-Any |
| LiquidAI/d1-Omni-2B | Audio-Text-to-Text |
| LiquidAI/d1-2B | Image-Text-to-Text |

集合页还为部分模型列出 GGUF、ONNX、MLX、FP8 或 NVFP4 变体链接。条目数、下载量、点赞数和更新时间会变化，本卡记录的是页面归档时看到的内容，不作为当前状态保证。

## 核实结果

- 归档页面文字将该集合描述为 LFM3 base 与 post-trained models；七个模型仓库及页面任务标签均来自该集合页。
- 页面链接了 LiquidAI 的 LFM3 介绍文章，但本次没有打开该文章或逐个审阅模型卡。
- 本归档包含集合页原始 HTML 和正文提取，不包含模型文件、推理代码或页面引用的外部图片。

## 判断

该集合展示了一个文本生成模型和视觉/音频/Omni 等不同任务标签的模型分支。仅从集合页的任务标签不能推断模型的质量、硬件要求、许可证或适用场景；这些需要回查各自模型卡和许可证。

## 限制

- 未核实七个仓库当前 revision、模型卡细节、许可证、量化文件可用性或硬件要求。
- 未下载权重、运行推理或比较不同变体。
- Hugging Face 集合页可能变动；条目、指标和更新时间仅代表 2026-10-28 的抓取快照。

## 相关项目

- 与 llm/ 下的模型部署和本地推理资料相关；这是官方集合页的快照。

## 来源

- URL: https://huggingface.co/collections/LiquidAI/lfm3
- Publisher: LiquidAI 官方 Hugging Face 账号集合页
- Capture record: tools/2026-10-28-090429.md
- Local page archive: storage/web/web-56ca43a9b1429bda4c92/0e2b4a9c6e92f5e7/content.md
- Checked: 2026-10-28
- Access: 集合页已读取并保存 HTML 与提取文本；未下载模型权重

## Knowledge Graph

~~~knowledge-graph
{
  "nodes": [
    {"id": "collection:liquidai-lfm3", "label": "LiquidAI LFM3 模型集合", "type": "model_collection"},
    {"id": "model:liquidai-lfm3-1.7b-base", "label": "LiquidAI/LFM3-1.7B-Base", "type": "model"},
    {"id": "model:liquidai-lfm3-1.7b", "label": "LiquidAI/LFM3-1.7B", "type": "model"},
    {"id": "model:liquidai-lfm3-vl-2b", "label": "LiquidAI/LFM3-VL-2B", "type": "model"},
    {"id": "model:liquidai-lfm3-audio-2b", "label": "LiquidAI/LFM3-Audio-2B", "type": "model"},
    {"id": "model:liquidai-lfm3-omni-2b", "label": "LiquidAI/LFM3-Omni-2B", "type": "model"},
    {"id": "model:liquidai-d1-omni-2b", "label": "LiquidAI/d1-Omni-2B", "type": "model"},
    {"id": "model:liquidai-d1-2b", "label": "LiquidAI/d1-2B", "type": "model"}
  ],
  "edges": [
    {"source": "collection:liquidai-lfm3", "target": "model:liquidai-lfm3-1.7b-base", "relation": "集合页将该模型列入 LFM3", "status": "source_claim", "evidence": "https://huggingface.co/collections/LiquidAI/lfm3"},
    {"source": "collection:liquidai-lfm3", "target": "model:liquidai-lfm3-1.7b", "relation": "集合页将该模型列入 LFM3", "status": "source_claim", "evidence": "https://huggingface.co/collections/LiquidAI/lfm3"},
    {"source": "collection:liquidai-lfm3", "target": "model:liquidai-lfm3-vl-2b", "relation": "集合页将该模型列入 LFM3", "status": "source_claim", "evidence": "https://huggingface.co/collections/LiquidAI/lfm3"},
    {"source": "collection:liquidai-lfm3", "target": "model:liquidai-lfm3-audio-2b", "relation": "集合页将该模型列入 LFM3", "status": "source_claim", "evidence": "https://huggingface.co/collections/LiquidAI/lfm3"},
    {"source": "collection:liquidai-lfm3", "target": "model:liquidai-lfm3-omni-2b", "relation": "集合页将该模型列入 LFM3", "status": "source_claim", "evidence": "https://huggingface.co/collections/LiquidAI/lfm3"},
    {"source": "collection:liquidai-lfm3", "target": "model:liquidai-d1-omni-2b", "relation": "集合页将该模型列入 LFM3", "status": "source_claim", "evidence": "https://huggingface.co/collections/LiquidAI/lfm3"},
    {"source": "collection:liquidai-lfm3", "target": "model:liquidai-d1-2b", "relation": "集合页将该模型列入 LFM3", "status": "source_claim", "evidence": "https://huggingface.co/collections/LiquidAI/lfm3"}
  ]
}
~~~


