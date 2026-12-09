---
type: github
status: processed
created: 2026-12-10
record_kind: knowledge_card
card_id: theta-neural-network-foundation-model
subcategory: 机器学习与科学计算
graph_include: true
summary: Theta 将神经网络权重编码为可微潜在表示，用于权重重建、模型比较和潜在空间优化。
key_points:
- README 报告 Theta-3B 重建六个网络的平均 top-1 为 55.0%，10 步潜在细化后为 65.3%，原模型为 77.7%。
- 潜在优化在三项任务上的几何平均提速为 1.46×；不同任务与检查点的速度比为 0.97×–2.25×。
- 项目代码采用 MIT 许可；预训练检查点的使用条款须按各自模型卡核对。
repositories:
- https://github.com/weightspacelabs/theta
archive_manifests:
- storage/repositories/weightspacelabs/theta/versions/7953fb4206bb00522661e397c56a4da22c9bd74d/manifest.json
discovery_urls:
- https://github.com/weightspacelabs/theta
---

# Theta：神经网络权重空间基础模型

## 项目要点

Theta 将神经网络参数视作可学习对象：条件变分自编码器把权重编码进紧凑、可微的潜在空间，再解码成模型权重。项目面向模型表示、重建、比较与潜在空间优化；其训练目标是权重重建，而非直接保持模型函数。

- README 将最大检查点 Theta-3B 描述为在 50,000 个开放权重模型上训练，这些模型从 Hugging Face 上超过 320 万个模型中筛选而来。LAPE 为层和张量结构提供条件信息；文本描述可进一步引导解码器，省略时使用检查点学习到的空描述。
- 推理包名为 `wsl-theta`，支持 Python 3.10 及以上，依赖 PyTorch、Transformers、Diffusers、Hugging Face Hub 和 Safetensors。README 展示 `WeightSpacePipeline` 的 `encode`/`decode` 流程和 `ThetaModel.from_pretrained` 接口。
- README 报告 Theta-3B 重建六个网络时，平均 ImageNet/CIFAR top-1 为 55.0%，经过 10 步潜在细化后为 65.3%；原始网络平均为 77.7%。其中 ImageNet ResNet-50 从 76.3% 降至 60.4%，细化后为 67.4%。
- 在 CIFAR-10 CNN、小型 ViT 和 Higgs MLP 三项任务上，README 报告潜在优化相对 Adam 的几何平均步数优势为 1.46×。单项结果随模型和任务变化，表格范围为 0.97×–2.25×。

## 使用与许可

可通过 `pip install wsl-theta` 安装。示例从 Hugging Face 加载 Theta 检查点，并将 PyTorch 模型传给 `WeightSpacePipeline` 编码和解码；已保存的本地 pipeline 可直接从目录加载。Git 仓库包含推理实现、测试与实验 notebook，预训练检查点由 Hugging Face 单独提供。

仓库代码的许可证是 MIT。README 提醒不同检查点可能有各自的使用条款，应查看对应 Hugging Face 模型卡。

## 限制与证据范围

权重重建效果不能直接代表模型行为等价；README 的实验结果显示，重建后的分类准确率仍低于原始网络。速度优势也因任务而异，部分配置未快于 Adam。以上性能数据均为上游在 README 中报告的实验结果。

本次核对了固定 commit 的 README、`pyproject.toml`、代码树和归档 manifest；未在本机安装或运行测试。

## 来源

- 固定版本 README：[weightspacelabs/theta](https://github.com/weightspacelabs/theta/blob/7953fb4206bb00522661e397c56a4da22c9bd74d/README.md)
- 包元数据：[pyproject.toml](https://github.com/weightspacelabs/theta/blob/7953fb4206bb00522661e397c56a4da22c9bd74d/pyproject.toml)
- 发现链接：https://github.com/weightspacelabs/theta
- 采集记录：`tools/2026-12-09-103005.md`
- 代码归档：`storage/repositories/weightspacelabs/theta/`
- Commit：`7953fb4206bb00522661e397c56a4da22c9bd74d`
- 核对日期：2026-12-10

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {
      "id": "project:weightspacelabs/theta",
      "label": "Weight Space Labs Theta",
      "type": "project"
    },
    {
      "id": "concept:neural-network-weight-space",
      "label": "神经网络权重空间学习",
      "type": "concept"
    },
    {
      "id": "method:conditional-vae",
      "label": "条件变分自编码器",
      "type": "method"
    },
    {
      "id": "model:theta-3b",
      "label": "Theta-3B",
      "type": "model"
    }
  ],
  "edges": [
    {
      "source": "project:weightspacelabs/theta",
      "target": "concept:neural-network-weight-space",
      "relation": "直接编码和解码神经网络权重",
      "status": "source_claim",
      "evidence": "https://github.com/weightspacelabs/theta/blob/7953fb4206bb00522661e397c56a4da22c9bd74d/README.md"
    },
    {
      "source": "project:weightspacelabs/theta",
      "target": "method:conditional-vae",
      "relation": "README 将其架构描述为条件变分自编码器",
      "status": "source_claim",
      "evidence": "https://github.com/weightspacelabs/theta/blob/7953fb4206bb00522661e397c56a4da22c9bd74d/README.md"
    },
    {
      "source": "model:theta-3b",
      "target": "project:weightspacelabs/theta",
      "relation": "是项目发布的最大检查点",
      "status": "source_claim",
      "evidence": "https://github.com/weightspacelabs/theta/blob/7953fb4206bb00522661e397c56a4da22c9bd74d/README.md"
    }
  ]
}
```
