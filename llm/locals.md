---
type: github
created: 2026-11-23
record_kind: knowledge_card
card_id: locals
summary: 面向 coding agents 的 Apple Silicon 本地推理服务，针对并发请求、结构化工具调用和长上下文设计。
key_points:
- 兼容 OpenAI、Anthropic 和 Ollama 客户端，示例包括 OpenCode、OpenHands、Cline、Aider 与 Claude Code。
- README 要求 Apple Silicon Mac 和 macOS 14+；16 GB 内存较合适，Locals 一次运行一个模型。
- 作者测得 M2 Pro 16 GB 上 Qwen3.5-4B 的 8 路总生成速率为 87→271 tokens/s，约 3.1 倍。
repositories:
- https://github.com/generated-computers/locals
archive_manifests:
- storage/repositories/generated-computers/locals/versions/40be24966d08938c6236cb146f9691930264141d/manifest.json
status: processed
graph_include: true
discovery_urls:
- https://github.com/Generated-Computers/Locals
---

# Locals：为本地 coding agents 优化的推理服务

## 项目要点

Locals 在 Apple Silicon Mac 上运行本地模型，面向需要长对话、并发 agent 和格式化工具调用的 coding agent，而不是只提供原始聊天界面。项目 README 列出 OpenCode、OpenHands、Cline、Aider、Claude Code 等集成，并提供兼容 OpenAI、Anthropic 或 Ollama 协议的调用入口。上游称其 GPU grammar decoding 和请求合批用于约束工具调用格式，并将长系统提示持久化到磁盘。[固定版本 README](https://github.com/Generated-Computers/Locals/blob/40be24966d08938c6236cb146f9691930264141d/README.md)

## 硬件与性能

项目要求 Apple Silicon（M1 或更新）及 macOS 14+；README 推荐 16 GB 内存，8 GB 可运行较小模型。Locals 一次运行一个模型。作者的基准文档以 MacBook Pro M2 Pro（19 核 GPU、16 GB）、Qwen3.5-4B、MLX 0.32 和 mlx-lm 0.32 测量；8 个并发请求时进程内总吞吐为 mlx-lm 87、Locals 271 tokens/s，约 3.1 倍。该结果是作者报告的特定机器与模型数据，本次未复测。[基准方法和数据](https://github.com/Generated-Computers/Locals/blob/40be24966d08938c6236cb146f9691930264141d/docs/benchmarks/README.md)

## 许可

仓库声明 Apache-2.0。

## 来源

- Repository: https://github.com/Generated-Computers/Locals
- Discovery URL: https://github.com/Generated-Computers/Locals
- Capture record: llm/2026-11-23-024427.md
- Archived code: storage/repositories/generated-computers/locals/
- Commit: 40be24966d08938c6236cb146f9691930264141d
- README: https://github.com/Generated-Computers/Locals/blob/40be24966d08938c6236cb146f9691930264141d/README.md
- Benchmark notes: https://github.com/Generated-Computers/Locals/blob/40be24966d08938c6236cb146f9691930264141d/docs/benchmarks/README.md
- Archive manifest: storage/repositories/generated-computers/locals/versions/40be24966d08938c6236cb146f9691930264141d/manifest.json
- Checked: 2026-11-23; manifest complete, 254 tree paths, no submodules.

## Knowledge Graph

 ```knowledge-graph
{"nodes":[{"id":"project:generated-computers/locals","label":"Locals","type":"project"},{"id":"capability:local-agent-inference","label":"本地 agent 推理服务","type":"capability"},{"id":"capability:concurrent-tool-calls","label":"并发请求与结构化工具调用","type":"capability"}],"edges":[{"source":"project:generated-computers/locals","target":"capability:local-agent-inference","relation":"README 将 Locals 定位为运行在 Apple Silicon 上的本地模型服务","status":"source_claim","evidence":"https://github.com/Generated-Computers/Locals/blob/40be24966d08938c6236cb146f9691930264141d/README.md"},{"source":"project:generated-computers/locals","target":"capability:concurrent-tool-calls","relation":"基准文档报告 M2 Pro 上 Qwen3.5-4B 的 8 路吞吐由 87 提升到 271 tokens/s","status":"source_claim","evidence":"https://github.com/Generated-Computers/Locals/blob/40be24966d08938c6236cb146f9691930264141d/docs/benchmarks/README.md"}]}
```
