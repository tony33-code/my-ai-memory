---
type: x
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: muse-long-video-workflow
subcategory: AI 视频与动画制作
graph_include: true
summary: "@jarvis11x 分享了用 Muse、豆包 Work 与 ChatGPT 制作长视频的个人流程，包括分镜、逐镜生成、人工审片和剪辑。产量与效果是作者自述，未独立验证。"
key_points:
- 文章描述三阶段工具组合及逐镜审核、复用角色/场景描述。
- 作者报告生成 488 个片段，未经独立验证。
- 六段 HLS 视频的清单与分段已保存；未合并或解码播放。
repositories: []
archive_manifests:
- storage/posts/x-2111026168526746057/a4d2ec0cae6f4906/manifest.json
discovery_urls:
- https://x.com/jarvis11x/status/2111026168526746057?s=12
---

# Muse 长视频制作工作流（作者自述）

## 内容

这是一套把生成式短片段整理成长视频的个人流程。作者按阶段尝试 Muse 单独生成、豆包 Work 与 Muse 配合，以及用 ChatGPT 制作静帧再交给 Muse 动起来；制作时把长内容切成约十秒镜头，复用角色和场景描述保持连贯，逐镜审核后再用 FFmpeg 拼接并人工审片。它提供的是分镜、生成、筛选和组装的工作方法，不是一个自动生成长片的软件。

输入是文稿或故事设定、角色/场景参考和镜头提示，产物是经挑选、拼接的长视频。

## 判断

逐镜审核与复用角色/场景描述可作为减少镜头漂移的工作流假设。效果受模型、素材、提示词和人工筛选影响；文章没有对照实验。

## 限制

未本机运行相关服务；488 个片段和质量声明未独立验证。HLS 资源未合并成 MP4，未解码或播放校验。

## 来源

- X Article: https://x.com/jarvis11x/status/2111026168526746057?s=12
- Inbox record: tools/2026-10-16-210552.md
- Article: storage/posts/x-2111026168526746057/a4d2ec0cae6f4906/content.md
- Manifest: storage/posts/x-2111026168526746057/a4d2ec0cae6f4906/manifest.json
- Checked: 2026-10-19; 正文、图片和六段视频 HLS 清单/分段已归档

## Knowledge Graph

```knowledge-graph
{
  "nodes":[
    {"id":"workflow:muse-long-video","label":"Muse 长视频制作工作流","type":"workflow"},
    {"id":"tool:muse","label":"Muse","type":"tool"},
    {"id":"tool:doubao-work","label":"豆包 Work","type":"tool"},
    {"id":"tool:chatgpt","label":"ChatGPT","type":"tool"}
  ],
  "edges":[
    {"source":"workflow:muse-long-video","target":"tool:muse","relation":"作者描述用于视频生成","status":"source_claim","evidence":"https://x.com/jarvis11x/status/2111026168526746057?s=12"},
    {"source":"workflow:muse-long-video","target":"tool:doubao-work","relation":"作者描述用于制作流程","status":"source_claim","evidence":"https://x.com/jarvis11x/status/2111026168526746057?s=12"},
    {"source":"workflow:muse-long-video","target":"tool:chatgpt","relation":"作者描述用于生成视频静帧","status":"source_claim","evidence":"https://x.com/jarvis11x/status/2111026168526746057?s=12"}
  ]
}
```
