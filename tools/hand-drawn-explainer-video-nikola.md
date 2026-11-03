---
type: github
status: processed
created: 2026-11-03
record_kind: knowledge_card
card_id: hand-drawn-explainer-video-nikola
subcategory: AI 视频与动画制作
graph_include: true
summary: 面向中文知识讲解的 Codex Skill，提供逐笔故事动画和 HTML/SVG 程序动画两条路线，可产出视频、字幕、时间轴与可编辑素材。
key_points:
- README 区分真实逐笔落墨与手绘风静图运动；两者不能混称。
- 逐笔路线的核心渲染无需 GPU 或本地模型权重；程序动画需 Node.js、浏览器和 HyperFrames。
- Skill/脚本为 Apache-2.0，内置逐笔后端为 MIT，示例媒体另有许可说明。
repositories:
- https://github.com/hi-nikola/hand-drawn-explainer-video-nikola
archive_manifests:
- storage/repositories/hi-nikola/hand-drawn-explainer-video-nikola/versions/3ee5d1c01fe8d34f5162c4aace418753f85bd0d9/manifest.json
discovery_urls:
- https://github.com/hi-nikola/hand-drawn-explainer-video-nikola
---

# Hand-drawn Explainer Video Nikola

## 项目要点

这是面向中文知识讲解视频的 Codex Skill，负责把主题、文稿或字幕转成有画面节奏的讲解成片。逐笔故事路线让线稿按语义区域逐步出现并保留已画内容；程序动画路线则用 HTML/SVG、GSAP 和 HyperFrames 排布人物、卡片、图形与文字。两者分别适合故事叙述和结构清晰的知识图解；手绘风静图运动不等于真实逐笔落墨。仓库案例包含 MP4、SRT、旁白时间轴和可编辑工程。[README](https://github.com/hi-nikola/hand-drawn-explainer-video-nikola/blob/3ee5d1c01fe8d34f5162c4aace418753f85bd0d9/README.md)

使用时提供主题、讲稿或 SRT，并说明希望逐笔绘制还是用图形动画表达；Skill 按路线组织画面、字幕和旁白，交付视频及可继续修改的素材。若只要提示词，也可选择提示词模式。

## 限制

- README 所列运行要求包括 Python 3.10+、FFmpeg/FFprobe；程序动画还需 Node.js、浏览器和 HyperFrames。首次安装依赖、生成插画或云端配音可能需要联网或付费服务。
- README 的成片与质量检查说明是项目自述；本机未安装依赖或生成视频，未独立验证渲染结果。
- 主 Skill、脚本和文档使用 Apache-2.0；vendor/srt-whiteboard-animation 保留 MIT。LICENSE-MEDIA.md 对原创示例媒体声明 CC BY 4.0，但仅限作者有权许可的内容；第三方素材、软件和商标仍按各自条款处理。

## 来源

- Repository: https://github.com/hi-nikola/hand-drawn-explainer-video-nikola
- Discovery URL: https://github.com/hi-nikola/hand-drawn-explainer-video-nikola
- Capture record: tools/2026-11-03-113652-github-hand-drawn-explainer-video-nikola.md
- Archived code: storage/repositories/hi-nikola/hand-drawn-explainer-video-nikola/
- Commit: 3ee5d1c01fe8d34f5162c4aace418753f85bd0d9
- README: https://github.com/hi-nikola/hand-drawn-explainer-video-nikola/blob/3ee5d1c01fe8d34f5162c4aace418753f85bd0d9/README.md
- License: https://github.com/hi-nikola/hand-drawn-explainer-video-nikola/blob/3ee5d1c01fe8d34f5162c4aace418753f85bd0d9/LICENSE
- Media license: https://github.com/hi-nikola/hand-drawn-explainer-video-nikola/blob/3ee5d1c01fe8d34f5162c4aace418753f85bd0d9/LICENSE-MEDIA.md
- Vendor license: https://github.com/hi-nikola/hand-drawn-explainer-video-nikola/blob/3ee5d1c01fe8d34f5162c4aace418753f85bd0d9/vendor/srt-whiteboard-animation/LICENSE
- Archive manifest: storage/repositories/hi-nikola/hand-drawn-explainer-video-nikola/versions/3ee5d1c01fe8d34f5162c4aace418753f85bd0d9/manifest.json
- Checked: 2026-11-03; complete fixed-commit tree has 86 files (76,921,285 blob bytes), verified against GitHub tree/blob hashes. Only this commit is retained; Git history was not downloaded.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:hi-nikola/hand-drawn-explainer-video-nikola", "label": "Hand-drawn Explainer Video Nikola", "type": "project"},
    {"id": "workflow:stroke-story-animation", "label": "逐笔故事动画", "type": "workflow"},
    {"id": "workflow:html-svg-procedural-animation", "label": "HTML/SVG 程序动画", "type": "workflow"},
    {"id": "license:apache-2.0", "label": "Apache License 2.0", "type": "license"},
    {"id": "license:mit", "label": "MIT License", "type": "license"}
  ],
  "edges": [
    {"source": "project:hi-nikola/hand-drawn-explainer-video-nikola", "target": "workflow:stroke-story-animation", "relation": "README describes continuous semantic-area stroke rendering", "status": "source_claim", "evidence": "https://github.com/hi-nikola/hand-drawn-explainer-video-nikola/blob/3ee5d1c01fe8d34f5162c4aace418753f85bd0d9/README.md"},
    {"source": "project:hi-nikola/hand-drawn-explainer-video-nikola", "target": "workflow:html-svg-procedural-animation", "relation": "README describes an HTML/SVG and HyperFrames route", "status": "source_claim", "evidence": "https://github.com/hi-nikola/hand-drawn-explainer-video-nikola/blob/3ee5d1c01fe8d34f5162c4aace418753f85bd0d9/README.md"},
    {"source": "project:hi-nikola/hand-drawn-explainer-video-nikola", "target": "license:apache-2.0", "relation": "Repository LICENSE covers the Skill, scripts and docs", "status": "source_claim", "evidence": "https://github.com/hi-nikola/hand-drawn-explainer-video-nikola/blob/3ee5d1c01fe8d34f5162c4aace418753f85bd0d9/LICENSE"},
    {"source": "project:hi-nikola/hand-drawn-explainer-video-nikola", "target": "license:mit", "relation": "The bundled stroke backend retains its MIT license", "status": "source_claim", "evidence": "https://github.com/hi-nikola/hand-drawn-explainer-video-nikola/blob/3ee5d1c01fe8d34f5162c4aace418753f85bd0d9/vendor/srt-whiteboard-animation/LICENSE"}
  ]
}
```
