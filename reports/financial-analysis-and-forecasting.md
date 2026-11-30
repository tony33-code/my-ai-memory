---
record_kind: topic_summary
reader_include: true
checked: 2026-11-30
summary: >-
  比较金融信息看板、投资决策原型、通用时间序列预测和新闻聚合工具，按数据来源与决策流程定位。
related_cards:
  - tools/ai-hedge-fund.md
  - tools/openstock.md
  - tools/timesfm.md
  - tools/trendradar.md
---

# 金融信息、预测与趋势监测

这组工具提供数据观察和研究入口，职责从新闻聚合、行情看板到预测模型与投资原型逐步增加。使用前先核对数据源授权、更新时间和模型适用范围；界面展示或回测结果本身不能证明预测可靠。

| 环节 | 项目 | 使用边界 |
| --- | --- | --- |
| 汇总新闻和 RSS 趋势 | [TrendRadar](../tools/trendradar.md) | MCP 查询本地已采集内容，时效取决于采集任务 |
| 查看行情、公司资料和 watchlist | [OpenStock](../tools/openstock.md) | 依赖用户配置的外部行情/新闻 API，数据可能延迟 |
| 预测一般时间序列 | [TimesFM](../tools/timesfm.md) | 预测质量要按目标序列做滚动回测；许可随代码和权重版本区分 |
| 研究投资代理与回测 | [AI Hedge Fund](../tools/ai-hedge-fund.md) | 项目限定为教育/研究原型，不实际下单 |

一条可审查的分析流程应保留数据时间戳、缺失值处理、训练/测试切分、基线模型和回测成本。先用看板理解数据，再评估预测和策略；不能把市场展示、模型预测和交易决策合并成一个未经验证的结论。

**证据范围**　2026-11-30 核对上述四张正式卡片和固定版本说明。本文描述的是工具职责；未接入付费数据服务、运行回测或验证预测收益。
