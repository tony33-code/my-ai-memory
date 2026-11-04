---
type: github
status: processed
created: 2026-11-05
record_kind: knowledge_card
card_id: wevisone-vl
subcategory: 视觉语言模型
graph_include: true
summary: WeVisOne-VL 是多模态视觉语言模型项目，统一目标级定位、计数与 OCR 等任务，以及像素级分割和抠图。
key_points:
- README 报告模型有 2B/4B 版本，并称像素解码器约 9.6M 参数。
- 基准表和能力均属作者报告；本次未复跑，仓库尚未提供微调代码。
- 论文链接为 arXiv:2610.31329，模型权重与演示见项目提供的链接。
repositories:
- https://github.com/Tencent/WeVisOne-VL
- https://github.com/tencent/wevisone-vl
archive_manifests:
- storage/repositories/tencent/wevisone-vl/versions/9a6bcd85404505df0d05cfb5d97512ccacf35dee/manifest.json
discovery_urls:
- https://github.com/Tencent/WeVisOne-VL
---

# WeVisOne-VL：视觉语言与像素级视觉任务

## 项目要点

固定版本 README 将 WeVisOne-VL 描述为覆盖目标级与像素级视觉任务的 VLM。目标级能力包括检测、指代定位、计数、指点和 OCR；像素级能力包括分割与抠图。项目提供 2B 与 4B 模型权重和演示，并称其像素解码器约有 9.6M 参数。

## 证据与限制

README 列出的基准表是项目报告的数据，本次未独立运行推理或复现评测。仓库尚未提供微调代码，因此目前可确认的是其公开推理、权重与演示入口，不能把 README 的能力描述等同于独立验证。论文链接为 arXiv:2610.31329。

## 来源

- Repository: https://github.com/Tencent/WeVisOne-VL
- Discovery URL: https://github.com/Tencent/WeVisOne-VL
- Capture record: `llm/2026-11-04-011753.md`
- Archived code: `storage/repositories/tencent/wevisone-vl/mirror.git`
- Commit: `9a6bcd85404505df0d05cfb5d97512ccacf35dee`
- README: https://github.com/Tencent/WeVisOne-VL/blob/9a6bcd85404505df0d05cfb5d97512ccacf35dee/README.md
- Paper: https://arxiv.org/abs/2610.31329
- Archive manifest: `storage/repositories/tencent/wevisone-vl/versions/9a6bcd85404505df0d05cfb5d97512ccacf35dee/manifest.json`
- Checked: 2026-11-05; manifest reports a complete fixed-commit archive.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:tencent/wevisone-vl","label":"WeVisOne-VL","type":"project"},{"id":"capability:visual-grounding","label":"目标级视觉定位","type":"capability"},{"id":"capability:pixel-level-segmentation","label":"像素级分割与抠图","type":"capability"},{"id":"paper:arxiv-2610.31329","label":"arXiv:2610.31329","type":"paper"}],"edges":[{"source":"project:tencent/wevisone-vl","target":"capability:visual-grounding","relation":"README 列出检测、指代、计数、指点与 OCR 等目标级能力","status":"source_claim","evidence":"https://github.com/Tencent/WeVisOne-VL/blob/9a6bcd85404505df0d05cfb5d97512ccacf35dee/README.md"},{"source":"project:tencent/wevisone-vl","target":"capability:pixel-level-segmentation","relation":"README 列出分割与抠图等像素级任务","status":"source_claim","evidence":"https://github.com/Tencent/WeVisOne-VL/blob/9a6bcd85404505df0d05cfb5d97512ccacf35dee/README.md"},{"source":"project:tencent/wevisone-vl","target":"paper:arxiv-2610.31329","relation":"README 链接该论文作为模型研究论文","status":"source_claim","evidence":"https://github.com/Tencent/WeVisOne-VL/blob/9a6bcd85404505df0d05cfb5d97512ccacf35dee/README.md"}]}
```
