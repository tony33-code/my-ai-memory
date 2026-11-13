---
type: github
status: processed
created: 2026-10-21
record_kind: knowledge_card
card_id: megatts3
subcategory: 语音合成模型
graph_include: true
summary: "MegaTTS 3 是 ByteDance 的 PyTorch 语音合成与声音克隆项目，扩散 Transformer 主干为 0.45B 参数，支持中英文和混合语种。模型检查点需另行获取；Windows 与 Docker 仍处测试阶段。"
key_points:
- "支持声音克隆和口音强度控制；细粒度发音及时长调节仍标为开发中。"
- "环境要求为 Python 3.10、PyTorch 2.6.0，Linux 是主要安装路径；Windows 与 Docker 指南仍在测试。"
- "WaveVAE 编码器参数未公开，推理需预提取说话人 latent；项目声明主要用于学术研究，克隆声音前需取得授权。"
repositories:
- https://github.com/bytedance/MegaTTS3
- https://github.com/bytedance/megatts3
archive_manifests:
- storage/repositories/bytedance/megatts3/versions/67395f2d590b48eea88f7f834469da333f48a161/manifest.json
discovery_urls:
- https://github.com/bytedance/MegaTTS3
---

# MegaTTS 3：中英双语语音合成与声音克隆

## 项目要点

MegaTTS 3 是中英双语语音合成与声音克隆项目，给定文本和说话人特征后生成语音，并提供控制量调节可懂度、音色相似度和口音表现。使用者需加载单独获取的模型检查点，并按示例准备说话人 latent；模型文件和依赖情况见下文。

生成示例把 `p_w`、`t_w` 作为控制量，用来调整可懂度、相似度和口音保留程度。预训练检查点需从 Google Drive 或 Hugging Face 单独下载；WaveVAE 编码器参数未随检查点提供，推理依赖预提取的说话人 latent 文件。

## 核实结果

- 固定版本根目录包含 `LICENSE`，其文本为 Apache License 2.0；README 也声明使用 Apache-2.0。
- 参数规模、语言能力、声音质量和口音控制均来自项目文档；本次没有独立测评或执行推理。

## 判断

项目提供了声音克隆与跨中英文语音生成的研究代码，并把权重下载与代码仓库分开。对部署而言，外部检查点、预提取 latent 的依赖及 Windows/Docker 的测试状态是实际限制。声音克隆可能涉及个人生物特征与同意问题；用于真实人物声音前应核验权利和授权。README 的学术用途声明不等同于技术性访问控制或完整的滥用防护。

## 限制

- 未下载权重，未核实模型在特定 GPU、显存或推理框架上的运行要求和性能。
- 本次未运行语音生成、说话人相似度或音质评测；README 的结果和特性陈述未独立复核。
- README 指定 WaveVAE 编码器参数未公开；仅基于固定版本说明，未核验外部存储是否有变化。
- Windows 与 Docker 安装路径在该 README 中仍处于测试阶段；跨平台可用性待实测。

## 相关项目

- 可作为中英双语 TTS、声音克隆和语音生成模型的候选参考；需要与本地硬件、授权数据来源和实际推理质量一起评估。

## 来源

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
