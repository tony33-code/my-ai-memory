---
type: github
status: processed
created: 2026-11-03
record_kind: knowledge_card
card_id: timesfm
subcategory: 时间序列预测
graph_include: true
summary: TimesFM 是 Google Research 发布的预训练时间序列预测模型及 Python 实现；固定提交的 README 将 TimesFM
  3.0 列为最新版本。
key_points:
- README 说明 3.0 支持多变量预测和过去/未来协变量；仓库示例包含 PyTorch 与 Apple MLX 路径。
- 源代码与 2.5 及更早权重采用 Apache-2.0；3.0 自托管权重另限非商业、非生产用途。
- 项目说明其开源版本不是 Google 官方支持产品；榜单成绩为项目报告，未独立复现。
repositories:
- https://github.com/google-research/timesfm
archive_manifests:
- storage/repositories/google-research/timesfm/versions/e51928e27119cb17bebc005be2696b75e0a9e688/manifest.json
discovery_urls:
- https://github.com/google-research/timesfm
---

# TimesFM：时间序列预测基础模型

## 项目要点

TimesFM 是 Google Research 发布的预训练时间序列预测模型及 Python 实现，用已有历史序列预测之后一段时间的数据。固定提交的 README 将 3.0 列为当前版本，并说明它支持单变量和多变量预测、历史协变量及已知的未来协变量；输出可包含点预测与分位数，适合对需求、指标或传感器序列生成预测区间。仓库另保留 2.5 及更早版本，并提供 PyTorch 与 Apple MLX 示例。[README](https://github.com/google-research/timesfm/blob/e51928e27119cb17bebc005be2696b75e0a9e688/README.md)

使用时安装对应后端、加载相应版本 checkpoint，传入历史数据和预测步数；若有协变量，可按其时间范围一并提供。具体版本的模型许可和性能证据见下文限制。

## 限制

- 源代码 LICENSE 是 Apache-2.0，但模型权重许可需按版本区分：README 称 2.5 及以前权重为 Apache-2.0，3.0 权重限制为非商业、非生产自托管使用。README 将 Google Cloud 商业/生产服务指向另行适用的 Google Cloud 条款；其链接到的 Hugging Face 权重许可并未固定到本次代码提交。
- README 报告 3.0 在多个基准上的排名，本机未下载权重、运行预测或独立验证性能。
- 项目声明开源版本不是 Google 官方支持产品。

## 来源

- Repository: https://github.com/google-research/timesfm
- Discovery URL: https://github.com/google-research/timesfm
- Capture record: tools/2026-11-03-113653-github-timesfm.md
- Archived code: storage/repositories/google-research/timesfm/
- Commit: e51928e27119cb17bebc005be2696b75e0a9e688
- README: https://github.com/google-research/timesfm/blob/e51928e27119cb17bebc005be2696b75e0a9e688/README.md
- Source license: https://github.com/google-research/timesfm/blob/e51928e27119cb17bebc005be2696b75e0a9e688/LICENSE
- TimesFM 3.0 checkpoint license referenced by README: https://huggingface.co/google/timesfm-3.0-pytorch/blob/main/LICENSE
- Archive manifest: storage/repositories/google-research/timesfm/versions/e51928e27119cb17bebc005be2696b75e0a9e688/manifest.json
- Checked: 2026-11-03; manifest reports complete and retains Git history in a 97,403,841-byte mirror.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:google-research/timesfm", "label": "TimesFM", "type": "project"},
    {"id": "task:time-series-forecasting", "label": "时间序列预测", "type": "task"},
    {"id": "feature:multivariate-covariates", "label": "多变量预测与协变量", "type": "capability"},
    {"id": "license:apache-2.0", "label": "Apache License 2.0", "type": "license"},
    {"id": "license:timesfm3-noncommercial", "label": "TimesFM 3.0 non-commercial license", "type": "license"}
  ],
  "edges": [
    {"source": "project:google-research/timesfm", "target": "task:time-series-forecasting", "relation": "README describes the repository as a pretrained forecasting model", "status": "source_claim", "evidence": "https://github.com/google-research/timesfm/blob/e51928e27119cb17bebc005be2696b75e0a9e688/README.md"},
    {"source": "project:google-research/timesfm", "target": "feature:multivariate-covariates", "relation": "README says TimesFM 3.0 supports multivariate forecasting and covariates", "status": "source_claim", "evidence": "https://github.com/google-research/timesfm/blob/e51928e27119cb17bebc005be2696b75e0a9e688/README.md"},
    {"source": "project:google-research/timesfm", "target": "license:apache-2.0", "relation": "Repository source code LICENSE is Apache-2.0", "status": "source_claim", "evidence": "https://github.com/google-research/timesfm/blob/e51928e27119cb17bebc005be2696b75e0a9e688/LICENSE"},
    {"source": "project:google-research/timesfm", "target": "license:timesfm3-noncommercial", "relation": "README states the 3.0 self-hosted checkpoint is restricted to non-commercial, non-production use", "status": "source_claim", "evidence": "https://github.com/google-research/timesfm/blob/e51928e27119cb17bebc005be2696b75e0a9e688/README.md"}
  ]
}
```
