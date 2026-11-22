---
type: web
created: 2026-11-23
record_kind: knowledge_card
card_id: inkling-2-mini-gguf
summary: Thinking Machines Inkling 2 Mini 的 Unsloth GGUF 量化分发，提供多档文件体积并可从 llama.cpp、Ollama
  或 vLLM 加载。
key_points:
- 原始模型卡列出 26.2B 总参数、3.4B 激活参数，图像与文本输入、文本输出及最高 1M-token 上下文。
- UD-Q4_K_M 文件约 16.61 GB；页面列出的 97.9% 指与 UD-Q8_K_XL 的 top-token 一致率，不是任务成功率。
- 原始模型建议 32 GB 级显存或 Apple Silicon 32 GB 设备；量化文件大小不等于完整运行内存。
archive_manifests:
- storage/web/web-7bbde4382a9fd7e8ef80/ee5bda526cdd4bd2/manifest.json
status: processed
graph_include: true
repositories: []
discovery_urls:
- https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
---

# Inkling-2-Mini-GGUF：Unsloth 量化分发

## 模型信息

Hugging Face 页面将该仓库标为 GGUF、多模态 image-text-to-text、MoE，并关联 Thinking Machines 的 `Inkling-2-Mini` 基础模型。原始模型卡称其接收文本与图像、输出文本，采用 24 层 decoder-only 架构，中间 12 层共享权重循环三次；模型总计 26.2B 参数、常规统计为 3.4B 激活参数，循环层计入后每 token 的有效激活参数约 5.4B。上下文窗口标称最高 1M token。[模型页与原始模型卡](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)

## 量化与运行

Unsloth 页列出多档动态 GGUF。示例 `UD-Q4_K_M` 文件约 16.61 GB；该页的量化表将它与 `UD-Q8_K_XL` 对比，列出平均 KLD 0.0108、top-token 一致率 97.9%。这些是量化比较指标，不等同于下游任务准确率。页面提供 llama.cpp、Ollama、vLLM、Docker Model Runner 等加载入口。

原始模型卡给出的约 20 GB 检查点使用 NVFP4/MXFP8，并将单台 DGX Spark、32 GB 或以上 Apple Silicon，以及约 32 GB 或以上显存列为支持/建议配置；这些硬件描述针对基础模型，实际量化版占用仍取决于所选量化、上下文和运行时。

## 许可与归档范围

页面列出 Apache-2.0。此次保存了模型页 HTML 与提取正文，没有下载模型权重或外部图像；没有在本机运行推理。

## 来源

- URL: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Discovery URL: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Capture record: llm/2026-11-23-000747.md
- Archived page: storage/web/web-7bbde4382a9fd7e8ef80/ee5bda526cdd4bd2/
- Archive manifest: storage/web/web-7bbde4382a9fd7e8ef80/ee5bda526cdd4bd2/manifest.json
- Checked: 2026-11-23; page archive complete.

## Knowledge Graph

 ```knowledge-graph
{"nodes":[{"id":"model:unsloth/inkling-2-mini-gguf","label":"Inkling-2-Mini-GGUF","type":"model"},{"id":"architecture:looped-moe-transformer","label":"循环式 MoE Transformer","type":"architecture"},{"id":"format:ud-q4-k-m","label":"UD-Q4_K_M GGUF","type":"model_format"}],"edges":[{"source":"model:unsloth/inkling-2-mini-gguf","target":"architecture:looped-moe-transformer","relation":"模型卡描述中间 12 层共享权重循环三次并混合图像与文本输入","status":"source_claim","evidence":"https://huggingface.co/unsloth/Inkling-2-Mini-GGUF"},{"source":"model:unsloth/inkling-2-mini-gguf","target":"format:ud-q4-k-m","relation":"Unsloth 页面提供约 16.61 GB 的 UD-Q4_K_M 量化文件","status":"source_claim","evidence":"https://huggingface.co/unsloth/Inkling-2-Mini-GGUF"}]}
```
