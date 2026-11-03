---
type: github
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: native-subtitle-quote-image
subcategory: "视觉设计与图片生成"
graph_include: true
summary: "native-subtitle-quote-image 是制作字幕拼图的 Python Skill/工具，可裁切视频原有字幕，也可把人工审核的文案叠加到真实画面；代码尚未本机运行。"
key_points:
- "原生字幕模式从视频画面裁取已有字幕，不重新绘制文字。"
- "脚本字幕模式把审核后的文字作为后期字幕绘制到画面。"
- "发布时仍需检查视频素材及第三方内容的使用权；代码许可为 MIT。"
repositories:
- https://github.com/chengyi-ai/native-subtitle-quote-image
archive_manifests:
- storage/repositories/chengyi-ai/native-subtitle-quote-image/versions/b250653b211eb5343330ba027e8f7ca724009062/manifest.json
discovery_urls:
- https://x.com/chengyi3629/status/2107427874731155490?s=46
---

# native-subtitle-quote-image

## 项目要点

native-subtitle-quote-image 是从视频中挑选语句和画面、制作字幕语录图的工具。输入可为本地视频或 YouTube 链接，流程会选句、取帧、拼图并逐张检查，最后输出 JPG；它区分画面原有字幕与后期绘制字幕，避免把两种来源混在一起。

固定版本文档：[README](https://github.com/chengyi-ai/native-subtitle-quote-image/blob/b250653b211eb5343330ba027e8f7ca724009062/README.md)。

- 支持本地视频或 YouTube 链接输入，经过选句、取帧、拼图和逐张检查后输出 JPG。
- 原生字幕模式只裁切画面里已有字幕；脚本字幕模式将审核过的文字后期绘制，避免把后期字幕误称为原始字幕。
- 可调整画布比例、字幕条、说话人前缀、重点句和自然比例布局。
- 依赖包括 Python 3.10+、Pillow、imageio-ffmpeg 或 FFmpeg；URL 模式另需 yt-dlp 和 JavaScript runtime。
- README 提供验证脚本与 GitHub Actions 检查说明；本次没有执行。

## 核实结果

- 代码与 Skill 指令采用 MIT License，根目录包含 LICENSE 文件。

- README 可见功能及安装方法均为仓库自述：[固定版本文档](https://github.com/chengyi-ai/native-subtitle-quote-image/blob/b250653b211eb5343330ba027e8f7ca724009062/README.md)。

## 判断

这类工具的主要边界是正确区分“画面内原生字幕”和“审核后绘制的后期字幕”。用户评论中提到用 Skill 提升账号粉丝数等案例是个体经验，无法证明增长由本工具导致。评论记录见 storage/posts/x-2107427874731155490/comment-context.md。

## 限制

- 本次没有安装 Skill、处理实际视频或比较输出质量。

- YouTube 获取、字体、编解码器和不同操作系统兼容性未做本地验证。

## 相关项目

- 与 Agent Skills、视频处理和自动化内容生产相关。
- MIT 许可证适用于仓库所附代码；项目提醒输入视频和输出中的第三方内容另有权利要求。

## 来源

- Repository: https://github.com/chengyi-ai/native-subtitle-quote-image
- Discovery URL: https://x.com/chengyi3629/status/2107427874731155490?s=46
- Capture record: tools/2026-10-07-210000-x-chengyi3629-31155490.md
- Archived code snapshot: storage/repositories/chengyi-ai/native-subtitle-quote-image/versions/b250653b211eb5343330ba027e8f7ca724009062/source/native-subtitle-quote-image-b250653b211eb5343330ba027e8f7ca724009062
- Source ZIP: storage/repositories/chengyi-ai/native-subtitle-quote-image/versions/b250653b211eb5343330ba027e8f7ca724009062/source.zip
- Captured commit: b250653b211eb5343330ba027e8f7ca724009062
- Checked: 2026-10-16
- Access: 固定 commit 源码快照已保存；未保存 Git 历史或其他分支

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
