---
record_kind: topic_summary
reader_include: true
checked: 2026-11-30
summary: >-
  区分通用视觉问答、视频理解、目标定位与像素级任务、文档 OCR 的输入输出和运行路径。
related_cards:
  - llm/qwen3-8-27b-gguf.md
  - llm/smolvlm2-256m-video-instruct.md
  - llm/unlimited-ocr.md
  - llm/wevisone-vl.md
---

# 视觉语言模型与文档理解

这组模型都接收视觉输入并输出文本，但任务粒度和部署负担差别明显。通用图像/视频问答、定位分割和文档结构解析应分别评估，不宜只用“支持多模态”作为选型依据。

| 任务 | 资料 | 选择重点 |
| --- | --- | --- |
| 图像与视频问答、长上下文视觉分析 | [Qwen3.8-27B-GGUF](../llm/qwen3-8-27b-gguf.md) | 27B 模型的量化档与实际内存；模型卡声明支持图像、视频输入 |
| 轻量视频描述、视觉问答或图像文字识别 | [SmolVLM2-256M-Video-Instruct](../llm/smolvlm2-256m-video-instruct.md) | 模型体量较小，输出仍是文本；不负责生成视频或图像 |
| 目标检测、指代定位、计数、分割和抠图 | [WeVisOne-VL](../llm/wevisone-vl.md) | 区分目标级与像素级能力，基准仍是项目报告 |
| 单页/多页文档和 PDF 页面解析 | [Baidu Unlimited-OCR](../llm/unlimited-ocr.md) | 按 Transformers、vLLM 或 SGLang 示例及目标 GPU 核对环境 |

评测时准备同一批目标文档或视频，分别记录识别准确性、结构保持、延迟和显存；OCR 可先看表格、跨页和混合版式，视频模型则要检查长片段中实体与事件是否保持一致。

**证据范围**　2026-11-30 核对上述四张正式卡片及对应模型卡/归档页面。模型能力和硬件要求按来源说明；未在本机复跑模型评测。
