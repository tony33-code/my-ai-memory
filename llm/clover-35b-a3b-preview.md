---
type: web
status: processed
created: 2026-10-29
record_kind: knowledge_card
card_id: clover-35b-a3b-preview
subcategory: 扩散语言模型
graph_include: true
summary: DiffuSpace 的 Clover-35B-A3B-Preview 发布文章将其描述为 35B 总参数、3B 激活参数的 MoE 扩散语言模型，并报告若干
  Agent、推理和端侧基准结果。本文只归档网页内容，性能与许可陈述均为发布方自述，尚未独立复测。
key_points:
- 固定网页 HTML 和提取正文已归档，来源为 DiffuSpace Clover-35B-A3B-Preview 发布文章。
- 文章自述模型采用 MoE 扩散架构，总参数 35B、激活参数 3B，并支持思考模式。
- 680 tokens/s、515 tokens/s 和 RTX 5070 Ti 的 101.8 tokens/s 均为发布方报告的测试结果。
- 文章称代码与权重采用 Apache 许可并提供 GitHub、Hugging Face 和 ModelScope 链接；本次没有核对这些仓库或许可全文。
archive_manifests:
- storage/web/web-7e5e82e5ecd6b21b6ff9/9eb4d7e688b4a3a6/manifest.json
repositories: []
discovery_urls:
- https://diffuspace.ai/blog/clover-35b/
---

# Clover-35B-A3B-Preview：DiffuSpace 扩散语言模型发布说明

## Source

- URL: https://diffuspace.ai/blog/clover-35b/
- Publisher / venue: DiffuSpace 官方博客（按该站点和文章自述）
- Capture record: `llm/2026-10-29-005537.md`
- Archived source: `storage/web/web-7e5e82e5ecd6b21b6ff9/9eb4d7e688b4a3a6/page.html`
- Extracted text: `storage/web/web-7e5e82e5ecd6b21b6ff9/9eb4d7e688b4a3a6/content.md`
- Archive manifest: `storage/web/web-7e5e82e5ecd6b21b6ff9/9eb4d7e688b4a3a6/manifest.json`
- Checked: 2026-10-29
- Access: HTML and extracted Chinese/English article text are available; linked model repositories were not inspected.

## Source Content

文章将 Clover-35B-A3B-Preview 描述为支持思考模式的混合专家扩散语言模型，总参数 350 亿、激活参数 30 亿。发布方称在六项 Agent 评测中表现领先，报告 SWE-bench Verified 73.6、Terminal-Bench 2.1 51.7 和 τ³ Overall 65.3。文章报告单张 NVIDIA GB300、BF16、batch size 1 的内部 Agent 场景生成速度为 680 tokens/s；单张 NVIDIA H200 的 Agent 任务速度为 515 tokens/s，并与 DFlash2 方案报告的 365 tokens/s 比较。文章还称 16 GB RTX 5070 Ti 上 INT4 部署在 MATH-500 达到 101.8 tokens/s。

文章称模型及相关代码采用 Apache 许可，权重和代码发布在 Hugging Face 与 GitHub，并支持 SGLang 和 llama.cpp 推理；网页也提供 ModelScope 与在线体验链接。以上模型能力、测试配置、分数、速度、许可和发布状态均为发布方文章自述。

## Verified Facts

- DiffuSpace 网页已完整下载并提取正文；manifest 标记归档完成。
- 本卡中的模型参数、基准分数、推理速度、兼容性和许可描述均来自文章本身，未作为独立测试结果。
- 本次只归档网页，没有下载模型权重、检视相关 GitHub/Hugging Face 文件或运行模型。

## Analysis

文章关注扩散语言模型在 agent 编程、工具调用和端侧推理中的速度与任务表现。其数字提供了进一步核对候选，但文章未在本次归档中给出完整可复现测试脚本和全部环境信息，因此不能直接据此推断在其他硬件、提示集、并发或推理框架下的实际表现。

## Unknowns and Limits

- 基准数据的测试脚本、提示词、采样设置、计时口径和独立复测情况未在本次来源核实。
- Apache 许可具体适用于哪些代码、权重和衍生内容，需要核对仓库 LICENSE 与模型卡。
- 文章提到的 GitHub、Hugging Face、ModelScope 仓库未作为本次归档目标，不代表其代码或权重已保存。
- 未在本地设备下载、部署或测试模型。

## Relation To My Research

- 可作为扩散 LLM、块扩散推理和 Agent 编程速度研究的候选条目；后续应与实际开放的模型卡、代码仓库和复现基准交叉核对。

## Research Value and Risks

对追踪大规模扩散 LLM 的发布、结构方向和性能主张有参考价值。当前证据是发布方文章，所有横向比较和速度数字都应先视为待独立复核的自述；部署可行性还受模型许可、权重获取条件、显存和推理引擎支持约束。

## Next Actions

- [ ] 阅读文章链接的模型卡和代码仓库，逐项核对许可证、推理配置与评测方法。
- [ ] 仅在需要评估部署时，按目标硬件复现端侧 INT4 或 Agent 推理测试。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "model:diffuspace/clover-35b-a3b-preview", "label": "Clover-35B-A3B-Preview", "type": "model"},
    {"id": "architecture:diffusion-moe-language-model", "label": "扩散 MoE 语言模型", "type": "architecture"},
    {"id": "capability:agentic-coding", "label": "Agent 编程与工具使用", "type": "capability"}
  ],
  "edges": [
    {"source": "model:diffuspace/clover-35b-a3b-preview", "target": "architecture:diffusion-moe-language-model", "relation": "发布文章称其为总参数 35B、激活参数 3B 的 MoE 扩散语言模型", "status": "source_claim", "evidence": "https://diffuspace.ai/blog/clover-35b/"},
    {"source": "model:diffuspace/clover-35b-a3b-preview", "target": "capability:agentic-coding", "relation": "发布文章称其在六项 Agent 评测中领先并报告相关分数", "status": "source_claim", "evidence": "https://diffuspace.ai/blog/clover-35b/"}
  ]
}
```
