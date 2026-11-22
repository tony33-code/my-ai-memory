---
type: github
created: 2026-11-23
record_kind: knowledge_card
card_id: heretic
summary: 通过可配置评分器与模型修改器搜索行为方向的开源 LLM 后处理工具，默认目标是降低拒答。
key_points:
- 使用 Optuna TPE 优化 modifier；默认 ARA 修改器与拒答率、KL divergence 评分器可组合。
- 支持自定义 scorer 和 modifier，也提供减少冗长、幽默或谄媚等预设配置。
- 上游 README 要求 Python 3.10+、PyTorch 2.6+；1.x 配置不兼容 2.x。
repositories:
- https://github.com/p-e-w/heretic
archive_manifests:
- storage/repositories/p-e-w/heretic/versions/aecd4a845a23be3f96ddc03b37b53a9195ee2566/manifest.json
status: processed
graph_include: true
discovery_urls:
- https://github.com/p-e-w/heretic
---

# Heretic：无需微调的模型行为修改

## 项目要点

Heretic 将模型行为修改表述为优化过程：Optuna 的 TPE 优化器把可插拔 modifier 的参数传给模型，并依据一个或多个 scorer 的分数共同优化。README 将 Arbitrary-Rank Ablation（ARA）列为默认 modifier，也保留方向性消融实现；默认配置的目标是压低拒答率，并以 KL divergence 约束修改幅度。其他配置可调整冗长、幽默、谄媚或情绪倾向。功能说明来自[固定版本 README](https://github.com/p-e-w/heretic/blob/aecd4a845a23be3f96ddc03b37b53a9195ee2566/README.md)。

## 使用条件与边界

- 上游给出的环境为 Python 3.10+ 和按硬件配置的 PyTorch 2.6+；README 报告默认配置处理 Qwen3-4B 在 RTX 3090 上约需 30–40 分钟。该运行数据未在本机复现。
- Heretic 默认修改模型权重以降低拒答，运行前应确认所选配置目标；按需启用 bitsandbytes 4-bit 量化可减少显存占用，但 README 提醒会有轻微准确度代价。
- Heretic 1.x 配置文件与 2.x 不兼容，迁移需按项目指南处理。

## 许可

仓库声明 GNU AGPL-3.0-or-later。

## 来源

- Repository: https://github.com/p-e-w/heretic
- Discovery URL: https://github.com/p-e-w/heretic
- Capture record: llm/2026-11-23-000903.md
- Archived code: storage/repositories/p-e-w/heretic/
- Commit: aecd4a845a23be3f96ddc03b37b53a9195ee2566
- README: https://github.com/p-e-w/heretic/blob/aecd4a845a23be3f96ddc03b37b53a9195ee2566/README.md
- Archive manifest: storage/repositories/p-e-w/heretic/versions/aecd4a845a23be3f96ddc03b37b53a9195ee2566/manifest.json
- Checked: 2026-11-23; manifest complete, 96 tree paths, no submodules or LFS files.

## Knowledge Graph

 ```knowledge-graph
{"nodes":[{"id":"project:p-e-w/heretic","label":"Heretic","type":"project"},{"id":"method:heretic-ara","label":"Arbitrary-Rank Ablation (ARA)","type":"method"},{"id":"capability:scorer-optimization","label":"评分器驱动的行为优化","type":"capability"}],"edges":[{"source":"project:p-e-w/heretic","target":"method:heretic-ara","relation":"README 将 ARA 描述为默认模型修改器","status":"source_claim","evidence":"https://github.com/p-e-w/heretic/blob/aecd4a845a23be3f96ddc03b37b53a9195ee2566/README.md"},{"source":"project:p-e-w/heretic","target":"capability:scorer-optimization","relation":"README 描述通过 Optuna TPE 按一个或多个可配置 scorer 优化 modifier 参数","status":"source_claim","evidence":"https://github.com/p-e-w/heretic/blob/aecd4a845a23be3f96ddc03b37b53a9195ee2566/README.md"}]}
```
