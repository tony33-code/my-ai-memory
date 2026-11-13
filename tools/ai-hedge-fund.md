---
type: github
status: processed
created: 2026-11-03
record_kind: knowledge_card
card_id: ai-hedge-fund
subcategory: 金融信息与市场工具
graph_include: true
summary: AI Hedge Fund 是教育和研究用途的投资决策原型，提供回测与模拟纸面组合；项目 README 明确称它不会实际下单。
key_points:
- 市场数据需 Financial Datasets API Key，或使用 Base 钱包通过 x402 按次付费；还需至少一个模型提供方密钥。
- 根 README 将项目限定为学习用途；hedge_fund/README 把重构版 v2 标为进行中，且尚未接入已发布的 v1 应用。
- 代码采用 MIT；策略表现和模拟结果没有在本机验证。
repositories:
- https://github.com/virattt/ai-hedge-fund
archive_manifests:
- storage/repositories/virattt/ai-hedge-fund/versions/131c00c6bf1b4a19e2dae3bc87650639124562c0/manifest.json
discovery_urls:
- https://github.com/virattt/ai-hedge-fund
---

# AI Hedge Fund：教育用途的投资代理原型

## 项目要点

AI Hedge Fund 是用于研究 AI 如何参与投资决策的开源原型。已发布的 v1 把投资代理、行情数据和交互式界面组合起来，提供历史回测与模拟纸面组合；进行中的 v2 进一步把代理或量化模型产生的观点交给确定性的组合、风险和执行逻辑处理，重点是将“分析观点”与“仓位及订单决策”分开。[根目录 README](https://github.com/virattt/ai-hedge-fund/blob/131c00c6bf1b4a19e2dae3bc87650639124562c0/README.md) [v2 设计](https://github.com/virattt/ai-hedge-fund/blob/131c00c6bf1b4a19e2dae3bc87650639124562c0/hedge_fund/README.md)

按根目录说明安装 `aihf` 并启动交互界面，配置行情数据来源和至少一个模型服务后，可选择历史回测或用虚拟资金运行 paper trading。权益曲线和逐次 session 记录见 v2 设计文档；由于该引擎仍在开发且未接入 v1，不能把这些设计产物当成已发布版功能。

## 限制

- 根 README 明确声明系统不会实际交易，也不提供投资建议；模拟账户使用虚拟资金。不要把示例回测或 paper 记录当成真实业绩。
- 读取行情/基本面需要外部数据服务或 x402 支付；投资代理还需模型提供方 API Key。README 声明这些密钥存放于用户配置目录，本机未配置密钥、连接数据或运行回测。
- v2 README 说明重构引擎仍在开发，live broker 也标记为计划中；代码 LICENSE 为 MIT。

## 来源

- Repository: https://github.com/virattt/ai-hedge-fund
- Discovery URL: https://github.com/virattt/ai-hedge-fund
- Capture record: tools/2026-11-03-113653-github-ai-hedge-fund.md
- Archived code: storage/repositories/virattt/ai-hedge-fund/
- Commit: 131c00c6bf1b4a19e2dae3bc87650639124562c0
- README: https://github.com/virattt/ai-hedge-fund/blob/131c00c6bf1b4a19e2dae3bc87650639124562c0/README.md
- v2 architecture README: https://github.com/virattt/ai-hedge-fund/blob/131c00c6bf1b4a19e2dae3bc87650639124562c0/hedge_fund/README.md
- License: https://github.com/virattt/ai-hedge-fund/blob/131c00c6bf1b4a19e2dae3bc87650639124562c0/LICENSE
- Archive manifest: storage/repositories/virattt/ai-hedge-fund/versions/131c00c6bf1b4a19e2dae3bc87650639124562c0/manifest.json
- Checked: 2026-11-03; complete fixed-commit tree has 148 files (1,581,307 blob bytes), but Git history was not downloaded.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:virattt/ai-hedge-fund", "label": "AI Hedge Fund", "type": "project"},
    {"id": "mode:paper-trading", "label": "模拟纸面交易", "type": "simulation"},
    {"id": "mode:backtesting", "label": "历史回测", "type": "simulation"},
    {"id": "data:financial-datasets", "label": "Financial Datasets", "type": "external-data"},
    {"id": "license:mit", "label": "MIT License", "type": "license"}
  ],
  "edges": [
    {"source": "project:virattt/ai-hedge-fund", "target": "mode:paper-trading", "relation": "README describes paper trading with simulated funds", "status": "source_claim", "evidence": "https://github.com/virattt/ai-hedge-fund/blob/131c00c6bf1b4a19e2dae3bc87650639124562c0/README.md"},
    {"source": "project:virattt/ai-hedge-fund", "target": "mode:backtesting", "relation": "README describes backtesting over historical data", "status": "source_claim", "evidence": "https://github.com/virattt/ai-hedge-fund/blob/131c00c6bf1b4a19e2dae3bc87650639124562c0/README.md"},
    {"source": "project:virattt/ai-hedge-fund", "target": "data:financial-datasets", "relation": "README lists Financial Datasets as a market-data source", "status": "source_claim", "evidence": "https://github.com/virattt/ai-hedge-fund/blob/131c00c6bf1b4a19e2dae3bc87650639124562c0/README.md"},
    {"source": "project:virattt/ai-hedge-fund", "target": "license:mit", "relation": "Repository LICENSE grants MIT terms", "status": "source_claim", "evidence": "https://github.com/virattt/ai-hedge-fund/blob/131c00c6bf1b4a19e2dae3bc87650639124562c0/LICENSE"}
  ]
}
```
