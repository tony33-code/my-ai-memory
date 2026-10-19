---
type: github
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: voicestudio
subcategory: AI 视频与动画制作
graph_include: true
summary: VoiceStudio 是开源语音克隆、语音设计、视频配音、转录和有声书桌面应用。README 描述 Electron、本地 API/MCP 与可选远程
  worker；应用为 AGPL-3.0，模型各有许可，未本机运行。
key_points:
- 两个 Inbox 记录指向同一仓库，统一归档到此卡。
- README 称支持 646 种语言并以 OmniVoice 为默认引擎之一；属项目自述。
- 克隆声音前应获得同意；需核对模型许可和硬件。
repositories:
- https://github.com/debpalash/VoiceStudio
- https://github.com/debpalash/voicestudio
archive_manifests:
- storage/repositories/debpalash/voicestudio/versions/d819ff54d93017bf4a5b34b605833162163c9e3c/manifest.json
discovery_urls:
- https://github.com/debpalash/VoiceStudio
---

# VoiceStudio

## Overview

开源语音与视频处理应用。两个 Inbox 捕获均指向同一仓库，本卡统一记录这两个 provenance 并复用同一份代码归档。

## Source

- Repository: https://github.com/debpalash/VoiceStudio
- Capture records:
  - tools/2026-10-16-013305.md
  - tools/2026-10-17-163547.md
- Captured commit: d819ff54d93017bf4a5b34b605833162163c9e3c
- Submodule: omnivoice-gallery at 22e8e6da806fb1904a75db99adb1759832b6ebd0
- README: https://github.com/debpalash/VoiceStudio/blob/d819ff54d93017bf4a5b34b605833162163c9e3c/README_CN.md
- Archive manifest: storage/repositories/debpalash/voicestudio/versions/d819ff54d93017bf4a5b34b605833162163c9e3c/manifest.json
- Checked: 2026-10-19; 固定 commit、中文 README 和子模块已归档，manifest 标记 complete

## Repository Description

README 自述提供语音克隆/设计、视频配音、转录和有声书功能，Electron 用于桌面/Web 界面，另提供本地 API/MCP 与可选远端 worker；默认引擎基于 OmniVoice，并自称支持 646 种语言。Tauri 路线已弃用。应用依赖模型权重及相应硬件；应用许可证不自动覆盖各模型许可。详见[固定 README](https://github.com/debpalash/VoiceStudio/blob/d819ff54d93017bf4a5b34b605833162163c9e3c/README_CN.md)。

## Verified Facts

仓库声明 AGPL-3.0；文档提示克隆声音前取得同意。以上来自项目许可证与 README，语言数量和效果未独立验证。

## Analysis

把语音、配音与文本处理集中在桌面工作流中，并提供自动化入口。效果受模型、权重、硬件和外部 worker 影响；声音使用应取得授权。

## Unknowns and Limits

未安装应用、下载模型或运行推理。语言覆盖与性能未验证；部署前核对 AGPL 义务及每个模型许可。

## Knowledge Graph

```knowledge-graph
{
  "nodes":[
    {"id":"project:debpalash/voicestudio","label":"VoiceStudio","type":"project"},
    {"id":"topic:voice-cloning","label":"语音克隆","type":"topic"},
    {"id":"topic:video-dubbing","label":"视频配音","type":"topic"},
    {"id":"protocol:mcp","label":"MCP","type":"protocol"}
  ],
  "edges":[
    {"source":"project:debpalash/voicestudio","target":"topic:voice-cloning","relation":"README 描述语音克隆","status":"source_claim","evidence":"https://github.com/debpalash/VoiceStudio/blob/d819ff54d93017bf4a5b34b605833162163c9e3c/README_CN.md"},
    {"source":"project:debpalash/voicestudio","target":"topic:video-dubbing","relation":"README 描述视频配音","status":"source_claim","evidence":"https://github.com/debpalash/VoiceStudio/blob/d819ff54d93017bf4a5b34b605833162163c9e3c/README_CN.md"},
    {"source":"project:debpalash/voicestudio","target":"protocol:mcp","relation":"README 描述本地 MCP/API","status":"source_claim","evidence":"https://github.com/debpalash/VoiceStudio/blob/d819ff54d93017bf4a5b34b605833162163c9e3c/README_CN.md"}
  ]
}
```
