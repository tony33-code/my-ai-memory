---
type: github
status: processed
created: 2026-11-05
record_kind: knowledge_card
card_id: kimi-k3-in-c
subcategory: 本地推理
graph_include: true
summary: kimi-k3-in-c 是用 C99 在 CPU 上读取外置 Kimi K3 权重的推理实验，主打低内存占用，代价是极慢的生成速度和极高磁盘需求。
key_points:
- 仓库不含模型权重；README 估算完整权重约 1.56 TB、磁盘空间约 1.7 TB。
- README 报告低内存模式可在约 8 GB RAM 运行，但约 32.69 秒/ token 的数据未由本次复测。
- 代码采用 Apache-2.0；模型权重许可另行适用，项目不授予其使用权。
repositories:
- https://github.com/FareedKhan-dev/kimi-k3-in-c
- https://github.com/fareedkhan-dev/kimi-k3-in-c
archive_manifests:
- storage/repositories/fareedkhan-dev/kimi-k3-in-c/versions/81bb6c23ccee2154bc35cad922588ab66494a9a9/manifest.json
discovery_urls:
- https://github.com/FareedKhan-dev/kimi-k3-in-c
---

# kimi-k3-in-c：CPU 上的低内存权重流式推理

## 项目要点

固定版本 README 将该项目描述为 C99 编写的 CPU 推理引擎，模型权重需由用户从外部取得；仓库不包含权重。项目针对约 2.78T 参数的 Kimi K3，README 估算完整检查点约 1.56 TB，并建议准备约 1.7 TB 可用磁盘空间。

README 报告的低内存模式可在约 8 GB RAM 运行，生成速度约 32.69 秒/token；这些数据来自项目文档和特定环境，本次未复测。其余更高内存模式也属于作者测量结果，不代表通用性能。

## 限制

当前实现是文本推理实验：README 列出的限制包括不支持工具调用、视觉输入、HTTP 服务和上下文压缩，上下文上限为 32768 tokens。低内存运行的代价是非常慢的生成速度，且依赖海量外置权重与磁盘读取。仓库的测试与参考输出声明未由本次运行验证。

代码声明 Apache-2.0；模型权重许可与代码许可不同，仓库不包含模型权重，也不授予权重使用权。

## 来源

- Repository: https://github.com/FareedKhan-dev/kimi-k3-in-c
- Discovery URL: https://github.com/FareedKhan-dev/kimi-k3-in-c
- Capture record: `llm/2026-11-04-013509.md`
- Archived code: `storage/repositories/fareedkhan-dev/kimi-k3-in-c/mirror.git`
- Commit: `81bb6c23ccee2154bc35cad922588ab66494a9a9`
- README: https://github.com/FareedKhan-dev/kimi-k3-in-c/blob/81bb6c23ccee2154bc35cad922588ab66494a9a9/README.md
- Archive manifest: `storage/repositories/fareedkhan-dev/kimi-k3-in-c/versions/81bb6c23ccee2154bc35cad922588ab66494a9a9/manifest.json`
- Checked: 2026-11-05; manifest reports a complete fixed-commit archive.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:fareedkhan-dev/kimi-k3-in-c","label":"kimi-k3-in-c","type":"project"},{"id":"model:kimi-k3","label":"Kimi K3","type":"model"},{"id":"capability:cpu-model-inference","label":"CPU 模型推理","type":"capability"}],"edges":[{"source":"project:fareedkhan-dev/kimi-k3-in-c","target":"model:kimi-k3","relation":"README 将 Kimi K3 列为该引擎的目标模型","status":"source_claim","evidence":"https://github.com/FareedKhan-dev/kimi-k3-in-c/blob/81bb6c23ccee2154bc35cad922588ab66494a9a9/README.md"},{"source":"project:fareedkhan-dev/kimi-k3-in-c","target":"capability:cpu-model-inference","relation":"README 描述使用 C99 在 CPU 上执行模型权重推理","status":"source_claim","evidence":"https://github.com/FareedKhan-dev/kimi-k3-in-c/blob/81bb6c23ccee2154bc35cad922588ab66494a9a9/README.md"}]}
```
