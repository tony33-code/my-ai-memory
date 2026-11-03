---
type: web
status: processed
created: 2026-10-19
record_kind: knowledge_card
card_id: unlimited-ocr
graph_include: true
summary: "百度 Unlimited-OCR 是面向文档解析的图像文本模型，模型页提供 Transformers、vLLM 与 SGLang 推理入口。Transformers 示例要求 Python 3.12.3、CUDA 12.9 和 NVIDIA GPU；AMD 支持未知，本机未测试。"
key_points:
- "页面展示单图、多页和 PDF 转图解析示例，使用 trust_remote_code。"
- "模型页列出 Transformers、vLLM、SGLang 部署方式，许可为 MIT。"
- "保存的是页面 HTML 与抽取正文，不是完整网站镜像；显存需求和其他硬件兼容性未知。"
repositories:
- https://huggingface.co/baidu/Unlimited-OCR
archive_manifests:
- storage/web/web-b7884da985bf42b8710f/9709286839b27a88/manifest.json
discovery_urls:
- https://huggingface.co/baidu/Unlimited-OCR
---

# Baidu Unlimited-OCR

## 项目要点

Unlimited-OCR 是用于图像文字识别与文档理解的视觉语言模型，目标输入包括单页图片、多页材料及 PDF 页面；模型返回文字或图文解析结果，可接入文档处理流程。使用者可按需要选择 Transformers、vLLM 或 SGLang 示例，具体运行环境保留在下文项目说明。

页面将任务标为 Image-Text-to-Text，给出单图、多页和 PDF 转图解析示例，并提供 Transformers、vLLM、SGLang 路径。示例使用 trust_remote_code。Transformers 推理说明针对 NVIDIA GPU，列出 Python 3.12.3 + CUDA 12.9；页面还链接 vLLM recipe。

## 核实结果

模型页：[Hugging Face](https://huggingface.co/baidu/Unlimited-OCR)；关联论文：[arXiv:2606.23050](https://arxiv.org/abs/2606.23050)。页面显示 MIT 许可和自定义代码加载方式。部署前应检查自定义代码与当前依赖。

## 判断

多页和 PDF 入口可用于评估长文档解析，但需先核实权重大小、显存、依赖与后端支持。页面中的 NVIDIA/CUDA 示例不能证明 AMD ROCm 可用。

## 限制

未下载模型、测试精度/吞吐或测量显存。未验证 AMD、vLLM、SGLang 的本机兼容性。网页归档不含完整图片和动态资源；页面可能更新。

## 来源

- Model page: https://huggingface.co/baidu/Unlimited-OCR
- Inbox record: llm/2026-10-19-065535.md
- Paper: https://arxiv.org/abs/2606.23050
- vLLM recipe: https://recipes.vllm.ai/baidu/Unlimited-OCR
- Archived page: storage/web/web-b7884da985bf42b8710f/9709286839b27a88/content.md
- Checked: 2026-10-19; HTML 与正文抽取已保存，动态资源不完整

## Knowledge Graph

```knowledge-graph
{
  "nodes":[
    {"id":"model:baidu/unlimited-ocr","label":"Baidu Unlimited-OCR","type":"model"},
    {"id":"task:document-parsing","label":"文档解析","type":"task"},
    {"id":"framework:vllm","label":"vLLM","type":"framework"}
  ],
  "edges":[
    {"source":"model:baidu/unlimited-ocr","target":"task:document-parsing","relation":"页面将模型用于图像与多页文档解析","status":"source_claim","evidence":"https://huggingface.co/baidu/Unlimited-OCR"},
    {"source":"model:baidu/unlimited-ocr","target":"framework:vllm","relation":"页面提供 vLLM 部署入口","status":"source_claim","evidence":"https://recipes.vllm.ai/baidu/Unlimited-OCR"}
  ]
}
```
