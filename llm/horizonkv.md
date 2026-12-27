---
type: github
status: processed
created: 2026-12-28
record_kind: knowledge_card
card_id: horizonkv
subcategory: 低层级推理与系统
graph_include: true
summary: HorizonKV 将冻结模型的冷 KV 缓存分层放到主机内存或 NVMe，限制活跃 GPU KV 工作集，并支持保存与恢复会话。
key_points:
- 支持按需读取冷缓存、异步预取和可选 AES-256-GCM 加密；完整归档 GQA 缓存需设置 l4_frac=1.0。
- Apple Silicon 提供 MLX 接入；PyTorch MLA 路径覆盖 CUDA、ROCm、MPS 和 CPU，vLLM 连接器仍为实验性。
repositories:
- https://github.com/ashhart/hkv
archive_manifests:
- storage/repositories/ashhart/hkv/versions/ad3fc476c7d9cf87050ebdb62b66689dc1b6f066/manifest.json
discovery_urls:
- https://github.com/ashhart/HKV
---

# HorizonKV：分层 KV 缓存与冷会话恢复

## 项目要点

固定版本将 KV 缓存分为热窗口与冷层，按页索引筛选并从 RAM 或 NVMe 读取候选块。自动分层模式可设置主机内存预算，超出后写入 NVMe；索引和异步预取减少每步读取。分层前填充按层处理长提示，避免一次保留全部层的临时 KV。会话可原子保存并在后续冷恢复；可选加密会话块及校验清单。[固定 README](https://github.com/ashhart/hkv/blob/ad3fc476c7d9cf87050ebdb62b66689dc1b6f066/README.md) [安全说明](https://github.com/ashhart/hkv/blob/ad3fc476c7d9cf87050ebdb62b66689dc1b6f066/SECURITY.md)

项目提供 MLX 的 `attach`、`prefill` 与 `hkv` 命令行，也提供 PyTorch MLA 和实验性 vLLM v1 KVConnector。标准 GQA 默认只归档一半层与 KV 组组合，未归档的淘汰 token 会丢弃；需要完整 L4 覆盖时设 `l4_frac=1.0`，并检查 `dropped_kv_tokens`。冷层存储随上下文增长，索引扫描与 I/O 也会影响时延。

## 限制与核实范围

README 的性能与召回数据来自项目提供的报告。其 Qwen4-35B-A3B 32K 长生成测试中，刷新间隔 16 的同步和异步模式均得 18/18，间隔 32 的异步模式为 17/18。CUDA/ROCm 的公开记录主要是单 GPU 合成 MLA 查找测试，多十亿参数预训练模型和多 GPU vLLM 集群仍需外部硬件验证。Windows 可用 PyTorch MLA 路径，MLX 执行依赖 Apple Silicon；原生 CUDA 扩展构建需相应工具链。此次只核对固定文档与代码归档，未复跑性能测试。[结果记录](https://github.com/ashhart/hkv/tree/ad3fc476c7d9cf87050ebdb62b66689dc1b6f066/reports) [Windows 指南](https://github.com/ashhart/hkv/blob/ad3fc476c7d9cf87050ebdb62b66689dc1b6f066/WINDOWS.md)

仓库采用 MIT 许可。原生 Zig SIMD 和 AES 实现可按需编译，Zig 0.17+ 为可选依赖，Python 要求 3.10+。[许可](https://github.com/ashhart/hkv/blob/ad3fc476c7d9cf87050ebdb62b66689dc1b6f066/LICENSE) [包配置](https://github.com/ashhart/hkv/blob/ad3fc476c7d9cf87050ebdb62b66689dc1b6f066/pyproject.toml)

## 来源

- Repository: https://github.com/ashhart/hkv
- Discovery URL: https://github.com/ashhart/HKV
- Capture record: `llm/2026-12-27-012646.md`
- Archived code: `storage/repositories/ashhart/hkv/`
- Commit: `ad3fc476c7d9cf87050ebdb62b66689dc1b6f066`
- Checked: 2026-12-28；145 个树条目，无子模块或 LFS 指针，固定版本归档完整。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id":"project:ashhart/hkv","label":"HorizonKV","type":"project"},
    {"id":"concept:kv-cache-offloading","label":"KV 缓存卸载","type":"concept"},
    {"id":"concept:layerwise-prefill","label":"逐层前填充","type":"concept"},
    {"id":"software:vllm","label":"vLLM","type":"software"},
    {"id":"concept:kv-session-persistence","label":"KV 会话持久化","type":"concept"}
  ],
  "edges": [
    {"source":"project:ashhart/hkv","target":"concept:kv-cache-offloading","relation":"将冷 KV 页分层存储至 RAM 或 NVMe 并按需读取","status":"source_claim","evidence":"https://github.com/ashhart/hkv/blob/ad3fc476c7d9cf87050ebdb62b66689dc1b6f066/README.md"},
    {"source":"project:ashhart/hkv","target":"concept:layerwise-prefill","relation":"提供逐层处理长提示的 prefill 接口","status":"source_claim","evidence":"https://github.com/ashhart/hkv/blob/ad3fc476c7d9cf87050ebdb62b66689dc1b6f066/README.md"},
    {"source":"project:ashhart/hkv","target":"software:vllm","relation":"提供实验性 vLLM v1 KVConnector","status":"source_claim","evidence":"https://github.com/ashhart/hkv/blob/ad3fc476c7d9cf87050ebdb62b66689dc1b6f066/README.md"},
    {"source":"project:ashhart/hkv","target":"concept:kv-session-persistence","relation":"支持保存及冷恢复缓存会话","status":"source_claim","evidence":"https://github.com/ashhart/hkv/blob/ad3fc476c7d9cf87050ebdb62b66689dc1b6f066/README.md"}
  ]
}
```
