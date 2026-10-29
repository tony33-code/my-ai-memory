---
type: x
status: processed
created: 2026-10-23
record_kind: knowledge_card
card_id: muse-first-frame-trailer-workflow
subcategory: AI 视频与动画制作
graph_include: true
summary: Jarvis 分享以参考图片作为首帧、用 Muse 生成长镜头先导片的提示词流程；效果和可复现性未独立核实。
key_points:
- 原帖建议先选参考图，再让 Muse 概括画面风格并以该图为首帧生成约 3 分钟、无台词的中国风先导片。
- 已归档原帖 MP4 和引用的 Alex 图片；媒体元数据标注 180 秒、1280×720，未独立播放验证。
- Muse 版本、生成效果、背景音乐来源和使用许可待核实。
archive_manifests:
- storage/posts/x-2113157755225669993/c1840edaa29937db/manifest.json
repositories: []
discovery_urls:
- https://x.com/jarvis11x/status/2113157755225669993?s=12
---

# Muse 参考图到长镜头先导片流程（作者自述）

## Source

- X: https://x.com/jarvis11x/status/2113157755225669993?s=12
- Author: Jarvis｜AI 商业实验室 (@jarvis11x)
- Capture record: tools/2026-10-23-002206.md
- Archived post: storage/posts/x-2113157755225669993/c1840edaa29937db/content.md
- Manifest: storage/posts/x-2113157755225669993/c1840edaa29937db/manifest.json
- Media: media/1.mp4 (原帖视频), media/2.webp (引用 @Alexvhyn 推文图片)
- Published: 2026-10-22 06:37:24 UTC；X 页面显示 14:37（Asia/Shanghai）
- Checked: 2026-10-28; 正文、MP4 和引用图片已保存，manifest 标记 complete
- Access: 原帖可访问；引用推文正文和图片可见；视频文件未解码播放

## Original Post Content

作者称其“解锁了 Muse video 的一个新玩法”：先选一张喜欢的图片发给 Muse；再要求 Muse 总结图片的风格、意境和感觉，并将图片作为首帧，制作一部约 3 分钟的长镜头先导片，包含视觉冲击较强的分镜，不需要台词，并搭配热门抖音中国风背景音乐。

原帖引用 @Alexvhyn 于 2026-10-21 发布的图片推文，文字为“来吧，面对吧！简中区的粑粑集中时刻来了”。引用来源：https://x.com/Alexvhyn/status/2112868500100243669。

## Verified Details

- X 页面显示作者为 @jarvis11x，发布时间为 2026-10-22 14:37（Asia/Shanghai）；gallery-dl 导出元数据给出 UTC 时间 06:37:24。
- gallery-dl 将原帖附件识别为一个 1280×720 MP4，元数据时长为 180 秒；归档保存了该 MP4 和引用图片，未进行解码或播放验证。
- 上述提示词、步骤、视频用途和“热门背景音乐”均为原作者描述，不代表对 Muse 的独立能力测试。

## Analysis

这条帖子展示了一个以参考图锁定首帧风格、再让视频模型扩展镜头的创作提示方式。画面一致性、镜头连续性、时长控制和音乐匹配仍受模型版本、生成设置与人工筛选影响；帖子没有提供可复现的模型版本或对照结果。

## Unknowns and Limits

- Muse 的产品身份、模型版本、生成参数及当前可用性未核实。
- 未判断归档视频的完整性、画面是否达到作者描述的目标或生成过程是否与提示词一致。
- 背景音乐来源、许可与平台使用条件待核实。
- 引用图片作者的授权范围待核实。

## Related Projects

- [Muse 长视频制作工作流](muse-long-video-workflow.md)：另一篇作者自述，涉及逐镜审核与长视频制作流程。
- [Muse 抖音 30 天实验](muse-douyin-30-day-experiment.md)：相关的 Muse 内容运营记录。

## My Notes

## Value

中等：保留了完整提示步骤和原帖视频，适合后续对照不同图生视频工作流；目前只能作为作者经验记录，不能作为生成效果或当前产品能力证明。

## Knowledge Graph

~~~knowledge-graph
{
  "nodes": [
    {"id": "post:jarvis11x-muse-first-frame-trailer", "label": "Muse 参考图先导片推文", "type": "post"},
    {"id": "tool:muse-video", "label": "Muse video", "type": "tool"},
    {"id": "concept:first-frame-image-conditioning", "label": "参考图作为首帧", "type": "video_workflow"},
    {"id": "post:alexvhyn-2112868500100243669", "label": "@Alexvhyn 引用图片推文", "type": "post"}
  ],
  "edges": [
    {"source": "post:jarvis11x-muse-first-frame-trailer", "target": "tool:muse-video", "relation": "作者称使用 Muse 制作先导片", "status": "source_claim", "evidence": "https://x.com/jarvis11x/status/2113157755225669993?s=12"},
    {"source": "post:jarvis11x-muse-first-frame-trailer", "target": "concept:first-frame-image-conditioning", "relation": "作者建议把参考图片作为生成视频首帧", "status": "source_claim", "evidence": "https://x.com/jarvis11x/status/2113157755225669993?s=12"},
    {"source": "post:jarvis11x-muse-first-frame-trailer", "target": "post:alexvhyn-2112868500100243669", "relation": "原帖引用该图片推文作为素材来源", "status": "source_claim", "evidence": "https://x.com/Alexvhyn/status/2112868500100243669"}
  ]
}
~~~
