---
type: github
status: processed
created: 2026-10-21
record_kind: knowledge_card
card_id: megatts3
subcategory: 语音合成模型
graph_include: true
summary: MegaTTS 3 是 ByteDance 发布的 PyTorch 语音合成与声音克隆项目；固定版本 README 自述其扩散 Transformer
  主干为 0.45B 参数，支持中英文和混合语种，并提供口音强度调节。源码归档完整且保留 Git 历史；Windows 和 Docker 部署仍标为测试中，模型检查点需另行获取。
key_points:
- 归档 commit 为 67395f2d590b48eea88f7f834469da333f48a161；Git 镜像约 1.37 MB，保留历史，无子模块，manifest
  无警告。
- README 自述支持中英文及混合语种、声音克隆和口音强度控制，fine-grained 发音/时长调节仍标为 coming soon。
- README 列出 Python 3.10、PyTorch 2.6.0；Linux 为主要说明环境，Windows 和 Docker 版本均处于测试阶段。
- 检查点在仓库之外另行下载；README 称 WaveVAE 编码器参数未公开，本地推理须使用预提取的说话人 latent。项目声明主要用于学术用途，克隆声音前仍需取得授权。
repositories:
- https://github.com/bytedance/MegaTTS3
- https://github.com/bytedance/megatts3
archive_manifests:
- storage/repositories/bytedance/megatts3/versions/67395f2d590b48eea88f7f834469da333f48a161/manifest.json
discovery_urls:
- https://github.com/bytedance/MegaTTS3
---

# MegaTTS 3：中英双语语音合成与声音克隆

## Overview

固定版本 README 将 MegaTTS 3 描述为官方 PyTorch 实现：使用 0.45B 参数的扩散 Transformer 主干，面向中英文语音生成和声音克隆，并提供口音强度控制。以上功能与性能均为仓库自述；本次仅归档并阅读文档，未安装、下载模型或运行推理。

## Category

AI 模型与语音生成 / 语音合成模型

## Source

- Repository: https://github.com/bytedance/MegaTTS3
- Discovery URL: https://github.com/bytedance/MegaTTS3
- Capture record: `llm/2026-10-21-091745.md`
- Archived code: `storage/repositories/bytedance/megatts3/mirror.git`
- Captured commit: `67395f2d590b48eea88f7f834469da333f48a161`
- README: https://github.com/bytedance/MegaTTS3/blob/67395f2d590b48eea88f7f834469da333f48a161/readme.md
- License: https://github.com/bytedance/MegaTTS3/blob/67395f2d590b48eea88f7f834469da333f48a161/LICENSE
- Archive manifest: `storage/repositories/bytedance/megatts3/versions/67395f2d590b48eea88f7f834469da333f48a161/manifest.json`
- Checked: 2026-10-21; manifest reports complete with no warnings or submodules. Mirror size is 1,366,939 bytes, below the 100,000,000-byte threshold, so Git history is retained.
- Access: fixed-commit README, license and code mirror are available. Pretrained checkpoints are hosted separately and are not part of the code archive; no model was downloaded or run.

## Repository Description

README 自述支持中文、英文与中英混合语音生成，包含声音克隆、口音强度控制及命令行推理示例。它说明 `p_w`、`t_w` 可用于调整可懂度、相似度和口音保留程度；细粒度发音/时长调整在该版本中仍标为开发中。README 同时介绍了对齐器、字素到音素模型和 WaveVAE 等子模块。

安装说明列出 Python 3.10 和 PyTorch 2.6.0。Linux 是主要安装说明环境；Windows 版本和 Docker 版本均被标注为测试中。预训练检查点需从 Google Drive 或 Hugging Face 单独下载。README 特别指出 WaveVAE 编码器参数未随检查点提供，推理需使用预提取的说话人 latent 文件。项目将自身主要定位为学术用途。

## Verified Facts

- 固定归档 commit 为 `67395f2d590b48eea88f7f834469da333f48a161`。源码镜像 1,366,939 字节，保留 Git 历史；manifest 标记 `complete: true`、`warnings: []`、`submodules: []`。
- 固定版本根目录包含 `LICENSE`，其文本为 Apache License 2.0；README 也声明使用 Apache-2.0。
- README 列出 Python 3.10 和 PyTorch 2.6.0；Windows 安装说明标注 “currently under testing”，Docker 说明也标注测试中。
- README 说明预训练检查点位于仓库外部；WaveVAE 编码器参数未提供，说明的推理方式依赖预提取的说话人 latent。仓库归档不包含外部检查点。
- 参数规模、语言能力、声音质量、口音控制等能力均为 README 自述；本次没有独立测评或执行推理。

## Analysis

项目提供了声音克隆与跨中英文语音生成的研究代码，并把权重下载与代码仓库分开。对部署而言，外部检查点、预提取 latent 的依赖及 Windows/Docker 的测试状态是实际限制。声音克隆可能涉及个人生物特征与同意问题；用于真实人物声音前应核验权利和授权。README 的学术用途声明不等同于技术性访问控制或完整的滥用防护。

## Unknowns and Limits

- 未下载权重，未核实模型在特定 GPU、显存或推理框架上的运行要求和性能。
- 本次未运行语音生成、说话人相似度或音质评测；README 的结果和特性陈述未独立复核。
- README 指定 WaveVAE 编码器参数未公开；仅基于固定版本说明，未核验外部存储是否有变化。
- Windows 与 Docker 安装路径在该 README 中仍处于测试阶段；跨平台可用性待实测。

## Relation To My Research

- 可作为中英双语 TTS、声音克隆和语音生成模型的候选参考；需要与本地硬件、授权数据来源和实际推理质量一起评估。

## Research Value and Risks

研究参考价值中等。仓库给出清晰的推理入口、依赖版本和外部检查点说明，但本次没有模型权重或运行结果。声音克隆需要关注录音授权、身份冒用风险和目标平台的合规要求；README 的学术用途声明不能替代这些审查。

## Next Action

- [ ] 若要部署，先确认检查点获取权限与说话人授权，再按固定 commit 准备模型和 latent，并在目标设备上测量显存、延迟、音质及口音控制效果。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:bytedance/megatts3", "label": "MegaTTS 3", "type": "project"},
    {"id": "concept:bilingual-speech-synthesis", "label": "中英双语语音合成", "type": "concept"},
    {"id": "feature:voice-cloning-and-accent-control", "label": "声音克隆与口音控制", "type": "feature"},
    {"id": "license:apache-2.0", "label": "Apache-2.0", "type": "license"}
  ],
  "edges": [
    {"source": "project:bytedance/megatts3", "target": "concept:bilingual-speech-synthesis", "relation": "README 自述支持中文、英文及混合语种语音生成，扩散 Transformer 主干为 0.45B 参数", "status": "source_claim", "evidence": "https://github.com/bytedance/MegaTTS3/blob/67395f2d590b48eea88f7f834469da333f48a161/readme.md"},
    {"source": "project:bytedance/megatts3", "target": "feature:voice-cloning-and-accent-control", "relation": "README 自述提供声音克隆和口音强度控制；部分细粒度控制仍在开发中", "status": "source_claim", "evidence": "https://github.com/bytedance/MegaTTS3/blob/67395f2d590b48eea88f7f834469da333f48a161/readme.md"},
    {"source": "project:bytedance/megatts3", "target": "license:apache-2.0", "relation": "固定版本根 LICENSE 与 README 声明 Apache-2.0 许可", "status": "verified", "evidence": "https://github.com/bytedance/MegaTTS3/blob/67395f2d590b48eea88f7f834469da333f48a161/LICENSE"}
  ]
}
```
