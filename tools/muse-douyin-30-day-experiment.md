---
type: x
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: muse-douyin-30-day-experiment
subcategory: "内容运营与创作者工具"
graph_include: true
summary: "作者提出让 Muse 自动完成抖音选题、脚本、视频生成和发布，并轮换三类内容做 30 天实验。现有材料只到设计和启动阶段，尚无完整结果。"
key_points:
  - "设定为人负责账号授权，Agent 承担重复内容生产流程。"
  - "三类内容轮流发布，适合进一步设计对照指标。"
  - "平台接口、自动发布权限和预期收益均未独立验证。"
archive_manifests:
- storage/posts/x-2108841636713337148/e10415db28eaa3d9/manifest.json
repositories: []
discovery_urls:
- https://x.com/7998l201/status/2108841636713337148?s=46
---

# Muse 自动运营抖音账号：30 天实验设计

## 内容

这是一份用 Muse 测试短视频账号自动化的实验设计，不是已经跑完的运营案例。设想由人负责账号注册和扫码授权，Muse 处理选题、脚本、视频生成与发布；每天约 21:00 发布，并在男友视角、古诗词、仙侠飞行三类内容间轮换。目标是观察不同主题的内容表现和自动化流程是否可行。

输入包括账号授权、主题方向及画面/旁白提示词，预期产物是每天一条视频和对应的播放、互动等记录；帖子只保存了设计与启动阶段，尚无完整实验结果。

## 核实结果

- 归档文章描述的是一项计划中的 30 天实验，截止这条帖子发布时尚未出现完整实验结果。证据：[原帖](https://x.com/7998l201/status/2108841636713337148?s=46)。
- 文章中关于平台 API 缺失、自动发布流程、每天发布频率和预期效果的描述均为作者说法；作者关于 Muse 能力、平台接口和账号权限的说法未独立核验。
- 附件含作者发布的实验视频与两张图片，归档清单记录了 SHA256。

## 判断

适合作为一个“人负责账号授权，Agent 负责重复内容工作流”的实验案例。若要评估实验结果，需要预先定义播放、互动、粉丝增长、违规率和人工干预等指标，并保留每天的输入、产物和失败记录；当前资料只保存了设计与启动阶段，不能据此判断自动运营效果。

## 限制

- 30 天后的实验数据和后续复盘没有在当前来源中。
- Muse 的后台执行范围、确认流程及抖音发布可行性未独立验证。
- 账号登录态、自动发布和平台规则风险未核实。

## 来源

- X: https://x.com/7998l201/status/2108841636713337148?s=46
- Author: @7998l201
- Capture record: tools/2026-10-10-210600-x-7998l201-13337148.md
- Checked: 2026-10-16
- Access: X 长文、2 张图片与 1 个 MP4 视频已保存

## Graph Relations

```knowledge-graph
{
  "nodes": [
    {"id":"experiment:muse-douyin-30day","label":"Muse 抖音 30 天实验","type":"experiment"},
    {"id":"service:muse-ai","label":"Muse AI","type":"service"},
    {"id":"platform:douyin","label":"抖音","type":"platform"},
    {"id":"concept:content-ab-test","label":"内容方向对比","type":"concept"}
  ],
  "edges": [
    {"source":"experiment:muse-douyin-30day","target":"service:muse-ai","relation":"计划使用 Agent 自动完成内容生产流程","status":"source_claim","evidence":"https://x.com/7998l201/status/2108841636713337148?s=46"},
    {"source":"experiment:muse-douyin-30day","target":"platform:douyin","relation":"拟在该平台每日发布内容","status":"source_claim","evidence":"https://x.com/7998l201/status/2108841636713337148?s=46"},
    {"source":"experiment:muse-douyin-30day","target":"concept:content-ab-test","relation":"轮换三类内容方向观察表现","status":"analysis","evidence":"https://x.com/7998l201/status/2108841636713337148?s=46"}
  ]
}
```
