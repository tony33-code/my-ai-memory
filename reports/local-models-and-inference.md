---
record_kind: topic_summary
reader_include: true
checked: 2026-11-30
summary: >-
  将本地模型工具、模型分发、行为修改和推理优化放入同一选型框架，并标出各自硬件与运行条件。
related_cards:
  - llm/clover-35b-a3b-preview.md
  - llm/deepseek-v4-1-flash-dynamic-v3-1.md
  - llm/heretic.md
  - llm/inkling-2-mini-gguf.md
  - llm/kimi-k3-in-c.md
  - llm/liquidai-lfm3-collection.md
  - llm/locals.md
  - llm/specpilot.md
  - llm/unsloth.md
  - tools/strata-local-ai.md
---

# 本地模型：运行、微调与推理优化

本地部署不是单一产品功能，而是模型文件、推理后端、客户端协议和硬件共同决定的路径。先按目标机器选模型格式，再看工具负责运行、微调还是加速；项目列出的硬件支持和吞吐数字应视作来源声明，直到目标机器上实测。

| 需求 | 可先看 | 关键限制 |
| --- | --- | --- |
| 桌面运行、微调或导出模型 | [Unsloth](../llm/unsloth.md)、[Strata](../tools/strata-local-ai.md) | README 提及 AMD/ROCm，但具体 GPU、驱动、模型组合需单独核实 |
| 为 coding agent 提供本地推理服务 | [Locals](../llm/locals.md) | 面向 Apple Silicon 和 macOS；并发与长上下文数字来自项目测量 |
| 选择 GGUF 模型与量化档 | [DeepSeek GGUF](../llm/deepseek-v4-1-flash-dynamic-v3-1.md)、[Inkling GGUF](../llm/inkling-2-mini-gguf.md)、[LFM3 集合](../llm/liquidai-lfm3-collection.md) | 按模型卡逐项核对格式、许可、上下文和内存需求 |
| 极低 RAM 条件下研究权重流式推理 | [kimi-k3-in-c](../llm/kimi-k3-in-c.md) | README 估算权重约 1.56 TB，生成速度极慢；权重不随代码提供 |
| 搜索推理配置或修改模型行为 | [SpecPilot](../llm/specpilot.md)、[Heretic](../llm/heretic.md) | SpecPilot 的环境针对 NVIDIA CUDA；Heretic 会改变行为，需重新评估目标任务 |
| 查看扩散式 LLM 发布说明 | [Clover-35B-A3B-Preview](../llm/clover-35b-a3b-preview.md) | 基准和速度为项目方报告，不能直接外推到其他硬件 |

较稳妥的评估顺序是：固定模型与量化档、核对许可和磁盘/显存、在目标运行时跑固定提示集、再测单请求与并发延迟。不要把“能加载”“能响应”“达到项目方基准”合并成同一个部署结论。

**证据范围**　2026-11-30 核对上述 10 张正式卡片及其固定版本说明。模型能力、硬件支持和性能按来源归因；本综述未重新下载权重或复跑基准。
