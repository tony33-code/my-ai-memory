---
type: github
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: native-subtitle-quote-image
subcategory: "视觉设计与图片生成"
graph_include: true
summary: >-
  native-subtitle-quote-image 是一个 Python Skill/工具，用于制作字幕拼图，并区分从画面裁切原生字幕与叠加人工审核字幕两种模式。README 和 MIT 许可已核对，代码尚未本机运行。
key_points:
  - "原生字幕模式保留视频里已有字幕的画面裁切。"
  - "脚本字幕模式将审核后的文字作为后期字幕绘制到真实画面。"
  - "发布时仍需检查视频素材及第三方内容的使用权。"
repositories:
- https://github.com/chengyi-ai/native-subtitle-quote-image
archive_manifests:
- storage/repositories/chengyi-ai/native-subtitle-quote-image/versions/b250653b211eb5343330ba027e8f7ca724009062/manifest.json
discovery_urls:
- https://x.com/chengyi3629/status/2107427874731155490?s=46
---

# native-subtitle-quote-image

## Overview

native-subtitle-quote-image 是一个 Python Skill/工具，用视频画面制作字幕拼图。README 明确分成两种模式：原生字幕模式裁切视频画面中已经烧录的字幕；脚本字幕模式将人工审核后的文字绘制到真实画面上，并标记为后期字幕。

## Category

开发工具 / 视频字幕

## Source

- Repository: https://github.com/chengyi-ai/native-subtitle-quote-image
- Discovery URL: https://x.com/chengyi3629/status/2107427874731155490?s=46
- Capture record: tools/2026-10-07-210000-x-chengyi3629-31155490.md
- Archived code snapshot: storage/repositories/chengyi-ai/native-subtitle-quote-image/versions/b250653b211eb5343330ba027e8f7ca724009062/source/native-subtitle-quote-image-b250653b211eb5343330ba027e8f7ca724009062
- Source ZIP: storage/repositories/chengyi-ai/native-subtitle-quote-image/versions/b250653b211eb5343330ba027e8f7ca724009062/source.zip
- Captured commit: b250653b211eb5343330ba027e8f7ca724009062
- Checked: 2026-10-16
- Access: 固定 commit 源码快照已保存；未保存 Git 历史或其他分支

## Repository Description

以下为该 commit 的根 README 自述：[README](https://github.com/chengyi-ai/native-subtitle-quote-image/blob/b250653b211eb5343330ba027e8f7ca724009062/README.md)。

- 支持本地视频或 YouTube 链接输入，经过选句、取帧、拼图和逐张检查后输出 JPG。
- 原生字幕模式只裁切画面里已有字幕；脚本字幕模式将审核过的文字后期绘制，避免把后期字幕误称为原始字幕。
- 可调整画布比例、字幕条、说话人前缀、重点句和自然比例布局。
- README 列出的依赖包括 Python 3.10+、Pillow、imageio-ffmpeg 或 FFmpeg；URL 模式另需 yt-dlp 和 JavaScript runtime。
- README 提供验证脚本与 GitHub Actions 检查说明；本次没有执行。

## Verified Facts

- 固定 commit README 声明代码与 Skill 指令采用 MIT License；归档快照包含 LICENSE 文件。
- 源码 ZIP 固定于 b250653b211eb5343330ba027e8f7ca724009062，解压后 74 个文件、约 4.9 MB；未发现 .gitmodules 或 Git LFS 指针。镜像没有保留历史。
- README 可见功能及安装方法均为仓库自述：[固定版本 README](https://github.com/chengyi-ai/native-subtitle-quote-image/blob/b250653b211eb5343330ba027e8f7ca724009062/README.md)。

## Analysis

这类工具的主要边界是正确区分“画面内原生字幕”和“审核后绘制的后期字幕”。用户评论中提到用 Skill 提升账号粉丝数等案例是个体经验，无法证明增长由本工具导致。评论记录见 storage/posts/x-2107427874731155490/comment-context.md。

## Unknowns and Limits

- 本次没有安装 Skill、处理实际视频或比较输出质量。
- 该归档为源码快照，未包含完整 Git 历史、其他分支、提交图或 tags。
- YouTube 获取、字体、编解码器和不同操作系统兼容性未做本地验证。

## Relation To My Research

- 与 Agent Skills、视频处理和自动化内容生产相关。
- MIT 许可证适用于仓库所附代码；README 提醒输入视频和输出中的第三方内容另有权利要求。

## Research Value and Risks

中高：双模式边界和质量检查流程写得具体，适合字幕拼图工作流参考。实际发布仍需核对原视频素材和第三方内容的使用权。

## Next Action

- [ ] 如需复现，按 README 安装依赖后用自有或获授权的视频先跑一个短样例。

## Graph Relations

```knowledge-graph
{
  "nodes": [
    {"id":"project:chengyi-ai/native-subtitle-quote-image","label":"native-subtitle-quote-image","type":"project"},
    {"id":"concept:burned-in-subtitles","label":"视频内烧录字幕","type":"concept"},
    {"id":"concept:post-rendered-subtitles","label":"后期绘制字幕","type":"concept"},
    {"id":"tool:ffmpeg","label":"FFmpeg","type":"tool"}
  ],
  "edges": [
    {"source":"project:chengyi-ai/native-subtitle-quote-image","target":"concept:burned-in-subtitles","relation":"原生模式从画面裁切既有字幕","status":"source_claim","evidence":"https://github.com/chengyi-ai/native-subtitle-quote-image/blob/b250653b211eb5343330ba027e8f7ca724009062/README.md"},
    {"source":"project:chengyi-ai/native-subtitle-quote-image","target":"concept:post-rendered-subtitles","relation":"脚本模式绘制经审核的台词","status":"source_claim","evidence":"https://github.com/chengyi-ai/native-subtitle-quote-image/blob/b250653b211eb5343330ba027e8f7ca724009062/README.md"},
    {"source":"project:chengyi-ai/native-subtitle-quote-image","target":"tool:ffmpeg","relation":"依赖 FFmpeg 或 imageio-ffmpeg 读取视频","status":"source_claim","evidence":"https://github.com/chengyi-ai/native-subtitle-quote-image/blob/b250653b211eb5343330ba027e8f7ca724009062/README.md"}
  ]
}
```
