---
type: x
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: wechat-creator-toolkit-roundup
subcategory: "内容运营与创作者工具"
graph_include: true
summary: >-
  这条 X 收藏整理了公众号选题、文章下载、敏感词检查、内容发布和同行监控等工具，并附带内容运营与变现观点。工具现状、收费和收益数据都未独立核实，因此清单适合作为后续调查入口。
key_points:
  - "原帖列举创作罐头、文章下载、零克查词、公众号后台和易撰等服务。"
  - "卡片没有验证这些服务目前的可用性、收费或功能。"
  - "商业价格与收益说法来自作者，不构成服务背书或市场数据。"
archive_manifests:
- storage/posts/x-2108185123921481843/f5073080be46aca5/manifest.json
repositories: []
discovery_urls:
- https://x.com/goan999999/status/2108185123921481843?s=46
---

# 微信公众号内容工具清单（来源自述）

## Source

- X: https://x.com/goan999999/status/2108185123921481843?s=46
- Author: @goan999999
- Capture record: tools/2026-10-08-231500-x-goan999999-21481843.md
- Checked: 2026-10-16
- Access: 原帖和 1 张图片已保存

## Original Post Content

作者建议将公众号作为内容沉淀渠道，并列出一组内容创作、选题、下载和合规检查工具：

1. 创作罐头：作者称用于发现低粉爆款选题，链接 czgts.cn/daily_hots/list。
2. 微信公众号文章下载：作者称可下载文章并分析内容结构，链接 down.mptext.top/dashboard/acco。
3. 零克查词：作者称用于敏感词检查，链接 lingkechaci.com。
4. 微信公众号后台：内容发布与用户承接入口，链接 mp.weixin.qq.com。
5. 易撰：作者称用于热点、原创度和同行内容监控，链接 yizhuan5.com。

作者还提到 CLI 工具可接入 Agent，并分享公众号广告、社群和服务变现等观点。

## Verified Details

- 上述清单及链接来自原帖；卡片没有独立访问、验证这些服务的当前状态、收费或功能。证据：[原帖](https://x.com/goan999999/status/2108185123921481843?s=46)。
- “AI 合作几千一条”等商业价格和公众号收益判断是作者陈述，不是核实后的市场数据。

## Analysis

这张卡是作者推荐清单和内容运营观点的归档，不构成服务背书。若要使用，应分别查看服务的官方页面、隐私政策和当前收费；涉及文章抓取时也要确认内容权利和平台规则。

## Unknowns and Limits

- 服务当前可用性、收费、API/CLI 能力和数据处理方式未核实。
- 作者提到的广告报价、变现能力和选题效果未提供原始数据。
- 评论区没有发现改变清单内容的实质补充。

## Related Projects

- 通用内容创作工具；未关联单一 GitHub 仓库。

## My Notes

## Value

中：可以作为待调查工具名单；服务特点及收益数据不应在未经核实的情况下当作事实引用。

## Graph Relations

```knowledge-graph
{
  "nodes": [
    {"id":"list:wechat-creator-tools","label":"微信公众号工具清单","type":"collection"},
    {"id":"tool:wechat-topic-research","label":"选题与热点工具","type":"tool"},
    {"id":"tool:wechat-article-download","label":"文章下载工具","type":"tool"},
    {"id":"tool:wechat-compliance-check","label":"敏感词检查工具","type":"tool"}
  ],
  "edges": [
    {"source":"list:wechat-creator-tools","target":"tool:wechat-topic-research","relation":"作者推荐用于选题和热点发现","status":"source_claim","evidence":"https://x.com/goan999999/status/2108185123921481843?s=46"},
    {"source":"list:wechat-creator-tools","target":"tool:wechat-article-download","relation":"作者推荐用于文章归档与分析","status":"source_claim","evidence":"https://x.com/goan999999/status/2108185123921481843?s=46"},
    {"source":"list:wechat-creator-tools","target":"tool:wechat-compliance-check","relation":"作者推荐用于敏感词检查","status":"source_claim","evidence":"https://x.com/goan999999/status/2108185123921481843?s=46"}
  ]
}
```
