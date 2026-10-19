---
type: x
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: scroll-animation-terms-for-ai-coding
subcategory: "开发与设计参考"
graph_include: true
summary: >-
  这条 X 收藏列出六种网页滚动动画术语，并链接到 Motion 的 React 文档，帮助把界面动效意图表达得更具体。术语只能作为起点，实际实现还需说明元素、触发条件和滚动容器。
key_points:
  - "术语包括 scroll-triggered、scroll-linked、parallax、sticky、scroll snap 和 horizontal scroll。"
  - "作者回复给出 Motion 官方 React 文档作为代码入口。"
  - "原帖没有完整实现规格或效果评估。"
archive_manifests:
- storage/posts/x-2107735426769551691/32995d98329fcf77/manifest.json
repositories: []
discovery_urls:
- https://x.com/yupi996/status/2107735426769551691?s=46
---

# 网页滚动动画术语与 Motion 参考

## Source

- X: https://x.com/yupi996/status/2107735426769551691?s=46
- Author: 程序员鱼皮（@yupi996）
- Capture record: `tools/2026-10-07-210800-x-yupi996-69551691.md`
- Checked: 2026-10-16
- Access: 原帖正文和视频已归档；评论只检查到首屏可见回复，非完整线程导出
- Archived post: `storage/posts/x-2107735426769551691/32995d98329fcf77/content.md`
- Archived video: `storage/posts/x-2107735426769551691/32995d98329fcf77/media/1.mp4`
- Video SHA256: `c8ef1cc9152f2e55946473d322b0d7c1cbd8969a46cdc0bf0eb94f6a88781cf4`

## Original Post Content

> 生怕你不知道 > 网页上那些滚动动画，其实都有专门的名字，直接报给 AI 比费力写提示词更好使！🤫
>
> 1️⃣ Scroll-triggered，滚进屏幕就自己播完，比如卡片淡入  
> 2️⃣ Scroll-linked，滚多少动多少，比如顶部的阅读进度条  
> 3️⃣ Parallax，背景比前景滚得慢  
> 4️⃣ Sticky，滚到顶就钉住，比如通讯录的字母标题  
> 5️⃣ Scroll Snap，一次停一屏  
> 6️⃣ Horizontal Scroll，往下滚，卡片横着走
>
> 下次跟 AI 说「导航栏用 Sticky，首屏背景做成 Parallax」就行！

## Verified Details

- 原帖显示作者为 @yupi996，发布时间显示为 2026-10-07 15:31；X 页面未提供可确认的时区信息。[原帖](https://x.com/yupi996/status/2107735426769551691?s=46)
- 作者在[回复](https://x.com/yupi996/status/2107735427105075598)中推荐 Motion 文档。短链实际指向 [Motion React scroll animation](https://motion.dev/docs/react-scroll-animations)。该官方文档分别介绍 scroll-triggered 和 scroll-linked 动画，并提供 `whileInView`、`useScroll` 示例。
- X 视频 HLS 清单包含一个初始化片段和三个媒体片段；已保存并按清单顺序拼接，存档 manifest 标记附件完整。MP4 顶层 box 边界有效；本机无 ffmpeg/ffprobe，因此没有做解码或播放校验。

## Analysis

- **判断：** 这组术语可把“滚动时希望界面怎么动”说得更明确，适合作为写给 AI 编程助手的意图标签。可靠实现仍需要补充目标元素、触发条件、滚动容器和重复/一次性行为等细节；这是根据原帖简述与 Motion 文档 API 示例作出的分析。
- Motion 作者回复把术语引向可运行的官方 React 示例，有助于从概念提示转到具体 API。原帖本身没有代码，也没有展示效果评估。

## Unknowns and Limits

- 原帖显示时间的时区待核实。
- 回复区只检查到首屏；“查看所有回复”要求登录，未导出完整评论。
- 视频已保存且结构检查通过，但未进行解码播放校验。
- `Scroll Snap`、`Horizontal Scroll` 等条目保留为作者的简要解释；本卡未逐项对照各框架实现。

## Related Projects

- [Motion for React scroll animation docs](https://motion.dev/docs/react-scroll-animations)

## Comment Context

作者补充回复及一条观点性回复见 `storage/posts/x-2107735426769551691/comment-context.md`。未把观点性回复写成已验证事实。

## Value

中：术语列表简洁，作者回复提供了官方代码文档入口；适合作为提示词和后续查文档的索引，不能替代具体实现规格或测试。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id":"post:yupi996/2107735426769551691","label":"网页滚动动画术语帖","type":"post"},
    {"id":"concept:scroll-triggered","label":"Scroll-triggered animation","type":"concept"},
    {"id":"concept:scroll-linked","label":"Scroll-linked animation","type":"concept"},
    {"id":"concept:parallax","label":"Parallax scrolling","type":"concept"},
    {"id":"tool:motion-for-react","label":"Motion for React","type":"tool"}
  ],
  "edges": [
    {"source":"post:yupi996/2107735426769551691","target":"concept:scroll-triggered","relation":"将进入视口触发动画作为一种滚动交互术语","status":"source_claim","evidence":"https://x.com/yupi996/status/2107735426769551691?s=46"},
    {"source":"post:yupi996/2107735426769551691","target":"concept:scroll-linked","relation":"将进度随滚动位置变化作为一种滚动交互术语","status":"source_claim","evidence":"https://x.com/yupi996/status/2107735426769551691?s=46"},
    {"source":"post:yupi996/2107735426769551691","target":"concept:parallax","relation":"用前后景滚动速度不同概述视差效果","status":"source_claim","evidence":"https://x.com/yupi996/status/2107735426769551691?s=46"},
    {"source":"post:yupi996/2107735426769551691","target":"tool:motion-for-react","relation":"作者回复推荐官方 React 滚动动画文档","status":"source_claim","evidence":"https://x.com/yupi996/status/2107735427105075598"},
    {"source":"tool:motion-for-react","target":"concept:scroll-triggered","relation":"官方文档提供 whileInView 示例","status":"verified","evidence":"https://motion.dev/docs/react-scroll-animations"},
    {"source":"tool:motion-for-react","target":"concept:scroll-linked","relation":"官方文档提供 useScroll 示例","status":"verified","evidence":"https://motion.dev/docs/react-scroll-animations"}
  ]
}
```
