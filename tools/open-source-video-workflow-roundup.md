---
type: github
status: processed
created: 2026-10-25
record_kind: knowledge_card
card_id: open-source-video-workflow-roundup
subcategory: AI 视频与动画制作
graph_include: true
summary: 归档并核对一条 X 帖列出的 11 个视频与多媒体创作项目；其中 8 个新仓库已保存固定 commit，另 3 个复用现有知识卡。仓库 README
  自述支持语音生成、代码动画、剪辑、频道运营和技术插图；推荐组合未经集成测试。
key_points:
- X 帖列出 11 个仓库；8 个为本次新归档，VoiceStudio、HyperFrames 和 Remotion Skills 复用已有卡片及代码归档。
- 8 个新归档均固定到 commit；YuE2-Studio 超过 100 MB，保留固定 commit 快照但未下载历史。
- 功能与依赖来自固定 commit 的 README 自述；本机未安装或运行这些工具。
repositories:
- https://github.com/Barty-Bart/motion-graphics
- https://github.com/Jakeschincariol/youtube-agent-skill
- https://github.com/barty-bart/motion-graphics
- https://github.com/charlie947/motion-graphics-skills
- https://github.com/debpalash/VoiceStudio
- https://github.com/heygen-com/hyperframes
- https://github.com/howseen-ai/claude-motion-design
- https://github.com/jakeschincariol/youtube-agent-skill
- https://github.com/kajisho5/ffmpeg-skill
- https://github.com/openbmb/VoxCPM
- https://github.com/openbmb/voxcpm
- https://github.com/remotion-dev/skills
- https://github.com/timoncool/YuE2-Studio
- https://github.com/timoncool/yue2-studio
- https://github.com/wheresryan22/anatomy
archive_manifests:
- storage/repositories/debpalash/voicestudio/versions/d819ff54d93017bf4a5b34b605833162163c9e3c/manifest.json
- storage/repositories/openbmb/voxcpm/versions/cce58a5b59303c9bd63d12f23afe6a49a4a80c59/manifest.json
- storage/repositories/timoncool/yue2-studio/versions/6315448fadc54dc131d65b582963a4fb490765d1/manifest.json
- storage/repositories/heygen-com/hyperframes/versions/4d6b5be33bda39c5f4572fbe383a3f5f6e68e315/manifest.json
- storage/repositories/barty-bart/motion-graphics/versions/3d83d987d658601d8a1269eb691622bdcd427335/manifest.json
- storage/repositories/charlie947/motion-graphics-skills/versions/229022ebca76972e119e36ada23a1648d51665ab/manifest.json
- storage/repositories/howseen-ai/claude-motion-design/versions/3d90d349ef3fdde9b7e89de4df4a2159c9e8697f/manifest.json
- storage/repositories/remotion-dev/skills/versions/1441a11e95db35443bd76bb318386c0d3ca00053/manifest.json
- storage/repositories/kajisho5/ffmpeg-skill/versions/1ae1bdf1ca0adbb1606fbca493948b1bbb2f83ff/manifest.json
- storage/repositories/jakeschincariol/youtube-agent-skill/versions/a2feb2104981a375ffd4f87ee04f4f5344ac43c6/manifest.json
- storage/repositories/wheresryan22/anatomy/versions/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/manifest.json
discovery_urls:
- https://x.com/fengdu2077/status/2113980587480396063?s=12
---

# X 推荐的 AI 视频与多媒体创作项目

## Overview

这条 X 帖列出 11 个 GitHub 项目，并把语音、动效制作、视频剪辑、频道运营和技术插图放在同一份清单中。帖子还建议将 VoiceStudio 用于语音、HyperFrames 用于渲染、FFmpeg Skill 用于剪辑、Anatomy 用于封面。该组合是作者的工作流建议，不代表项目之间已验证互通。

## Category

通用软件与 AI 创作工具；关联内容运营与创作者工具。

## Source

- Discovery URL: https://x.com/fengdu2077/status/2113980587480396063?s=12
- Capture record: tools/2026-10-25-231712.md
- Checked: 2026-10-28
- Access: 已读取推文正文和链接；已按固定 commit 读取本次 8 个仓库的 README
- Archived code: 8 个新仓库均保存固定 commit 代码快照；3 个已归档项目复用既有快照
- Commit details: 各仓库固定 commit 与本地 manifest 见下表及 front matter
- Archive history: YuE2-Studio 仅保留固定 commit 的浅快照；其余 7 个新仓库保留了 Git 历史

## Repository Description

表中功能、安装方式和要求均为对应 README 的自述；代码未运行验证。VoiceStudio、HyperFrames 和 Remotion Skills 已有归档与卡片，直接复用。

| 项目与固定 README | commit 与归档 manifest | README 自述 |
| --- | --- | --- |
| [VoiceStudio](https://github.com/debpalash/VoiceStudio/blob/d819ff54d93017bf4a5b34b605833162163c9e3c/README_CN.md) | d819ff54d93017bf4a5b34b605833162163c9e3c；storage/repositories/debpalash/voicestudio/versions/d819ff54d93017bf4a5b34b605833162163c9e3c/manifest.json | 复用既有语音克隆与视频处理知识卡。 |
| [VoxCPM](https://github.com/OpenBMB/VoxCPM/blob/cce58a5b59303c9bd63d12f23afe6a49a4a80c59/README.md) | cce58a5b59303c9bd63d12f23afe6a49a4a80c59；storage/repositories/openbmb/voxcpm/versions/cce58a5b59303c9bd63d12f23afe6a49a4a80c59/manifest.json | README 介绍免 tokenizer 的多语种语音生成，VoxCPM2 提供语音设计与克隆；其安装要求包含 Python、PyTorch 和 CUDA。 |
| [YuE2-Studio](https://github.com/timoncool/YuE2-Studio/blob/6315448fadc54dc131d65b582963a4fb490765d1/README.md) | 6315448fadc54dc131d65b582963a4fb490765d1；storage/repositories/timoncool/yue2-studio/versions/6315448fadc54dc131d65b582963a4fb490765d1/manifest.json | README 介绍桌面歌曲创作与可编辑乐谱；写明 Windows x64 与 NVIDIA 6 GB 显存条件，AMD/Intel Vulkan 支持仍属实验性。 |
| [HyperFrames](https://github.com/heygen-com/hyperframes/blob/4d6b5be33bda39c5f4572fbe383a3f5f6e68e315/README.md) | 4d6b5be33bda39c5f4572fbe383a3f5f6e68e315；storage/repositories/heygen-com/hyperframes/versions/4d6b5be33bda39c5f4572fbe383a3f5f6e68e315/manifest.json | 复用既有视频制作 Skills 聚合卡，包含该项目的固定版本核对。 |
| [Barty-Bart/motion-graphics](https://github.com/Barty-Bart/motion-graphics/blob/3d83d987d658601d8a1269eb691622bdcd427335/README.md) | 3d83d987d658601d8a1269eb691622bdcd427335；storage/repositories/barty-bart/motion-graphics/versions/3d83d987d658601d8a1269eb691622bdcd427335/manifest.json | README 列出 6 个视频剪辑 Skills，覆盖 B-roll、物体抠像、产品演示、短宣传片和音效；提供 skills CLI 安装说明。 |
| [Charlie Motion Graphics Skills](https://github.com/charlie947/motion-graphics-skills/blob/229022ebca76972e119e36ada23a1648d51665ab/README.md) | 229022ebca76972e119e36ada23a1648d51665ab；storage/repositories/charlie947/motion-graphics-skills/versions/229022ebca76972e119e36ada23a1648d51665ab/manifest.json | README 称有 15 个 Skills，覆盖品牌设定、脚本与动效规划、动画制作和导出；README 的有序工作流段落另称 14 个 Skills。 |
| [Claude Motion Design](https://github.com/howseen-ai/claude-motion-design/blob/3d90d349ef3fdde9b7e89de4df4a2159c9e8697f/README.md) | 3d90d349ef3fdde9b7e89de4df4a2159c9e8697f；storage/repositories/howseen-ai/claude-motion-design/versions/3d90d349ef3fdde9b7e89de4df4a2159c9e8697f/manifest.json | README 介绍用 HTML、Playwright 和 FFmpeg 按时间确定性渲染视频；依赖 Python 包和 Chromium。 |
| [Remotion Skills](https://github.com/remotion-dev/skills/tree/1441a11e95db35443bd76bb318386c0d3ca00053) | 1441a11e95db35443bd76bb318386c0d3ca00053；storage/repositories/remotion-dev/skills/versions/1441a11e95db35443bd76bb318386c0d3ca00053/manifest.json | 复用既有视频制作 Skills 聚合卡。 |
| [FFmpeg Skill](https://github.com/kajisho5/ffmpeg-skill/blob/1ae1bdf1ca0adbb1606fbca493948b1bbb2f83ff/README.md) | 1ae1bdf1ca0adbb1606fbca493948b1bbb2f83ff；storage/repositories/kajisho5/ffmpeg-skill/versions/1ae1bdf1ca0adbb1606fbca493948b1bbb2f83ff/manifest.json | README 称含 42 个本地 FFmpeg/FFprobe 工具，提供探测、编辑、检查与交付工作流；示例安装命令为 npx ffmpeg-skill。 |
| [YouTube Agent Skill](https://github.com/Jakeschincariol/youtube-agent-skill/blob/a2feb2104981a375ffd4f87ee04f4f5344ac43c6/README.md) | a2feb2104981a375ffd4f87ee04f4f5344ac43c6；storage/repositories/jakeschincariol/youtube-agent-skill/versions/a2feb2104981a375ffd4f87ee04f4f5344ac43c6/manifest.json | README 称提供 11 个 YouTube 频道 Skills；生成内容由用户自行发布，仓库不自动发布。 |
| [Anatomy](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/README.md) | 1482e8469b0a9e0d8cc18ea2740a01423d29ae80；storage/repositories/wheresryan22/anatomy/versions/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/manifest.json | README 介绍生成交互式等距技术插图，可输出 SVG、WebGL 或 3D；3D 模式被标为 beta，列出的开发条件含 Node.js 与 Chromium。 |

## Verified Facts

- 推文页面将这 11 个项目作为推荐清单，并提出“语音—渲染—剪辑—封面”的组合建议；来源：[原帖](https://x.com/fengdu2077/status/2113980587480396063?s=12)。
- 8 个新仓库已归档固定 commit，并按仓库 README 读取了功能与安装信息。对应 commit 与直接来源链接列于上表；manifest 记录归档方式、完整性和内容校验。
- VoxCPM 和 YuE2-Studio 涉及模型生成；具体效果与性能未在本机复现。YuE2-Studio 的兼容性限制按其 README 原文保留。
- HyperFrames 和 Remotion Skills 的固定版本说明沿用已有卡片 [Codex 视频制作 Skills 清单与 SaaS 服务工作流](tools/ai-video-production-skills-saas-workflow.md)；VoiceStudio 沿用 [VoiceStudio](tools/voicestudio.md)。

## Analysis

- 判断：这是一份跨语音合成、视频动画、文件剪辑、频道管理和技术插图的工具目录，不是已集成的单一产品。该判断来自各固定版本 README 描述的独立安装与输入/输出流程。
- 判断：帖子推荐的串联方向可作为待试验草案；项目间的数据格式、自动化接口、授权和硬件需求仍需逐项确认。帖子未提供互操作测试，本次也没有运行。
- 观察：Charlie Motion Graphics Skills 的 README 同时出现“15 个 Skills”和“14 个 Skills 的有序流程”两种口径；本卡保留其文字差异，没有推定缺失或重复项。
- 帖主对各仓库角色的推荐属于来源观点，不能据此断言工具效果、质量、免费条件或商业可行性。

## Relation To My Research

- [VoiceStudio](tools/voicestudio.md)：复用既有语音及视频处理卡。
- [Codex 视频制作 Skills 清单与 SaaS 服务工作流](tools/ai-video-production-skills-saas-workflow.md)：复用 HyperFrames 与 Remotion Skills 的归档核对，并与既有视频工具清单关联。

## Research Value and Risks

中：将分散项目固定到可复查的 commit，并标出 README 说法与集成证据边界。安装前须复核每个项目的环境、模型许可和硬件条件；该卡不构成互通或效果验收。

## Next Action

- [ ] 选定一个具体制作环节，再对照对应 README 与本机环境做独立试用

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "xpost:2113980587480396063", "label": "fengdu2077 视频与多媒体项目推荐帖", "type": "x_post"},
    {"id": "workflow:ai-video-multimedia-creation", "label": "AI 视频与多媒体创作流程", "type": "workflow"},
    {"id": "repo:openbmb/voxcpm", "label": "VoxCPM", "type": "project"},
    {"id": "repo:timoncool/yue2-studio", "label": "YuE2-Studio", "type": "project"},
    {"id": "repo:barty-bart/motion-graphics", "label": "Barty Motion Graphics", "type": "project"},
    {"id": "repo:charlie947/motion-graphics-skills", "label": "Charlie Motion Graphics Skills", "type": "project"},
    {"id": "repo:howseen-ai/claude-motion-design", "label": "Claude Motion Design", "type": "project"},
    {"id": "repo:kajisho5/ffmpeg-skill", "label": "FFmpeg Skill", "type": "project"},
    {"id": "repo:jakeschincariol/youtube-agent-skill", "label": "YouTube Agent Skill", "type": "project"},
    {"id": "repo:wheresryan22/anatomy", "label": "Anatomy", "type": "project"},
    {"id": "repo:debpalash/voicestudio", "label": "VoiceStudio", "type": "project"},
    {"id": "repo:heygen-com/hyperframes", "label": "HyperFrames", "type": "project"},
    {"id": "repo:remotion-dev/skills", "label": "Remotion Skills", "type": "project"}
  ],
  "edges": [
    {"source": "xpost:2113980587480396063", "target": "workflow:ai-video-multimedia-creation", "relation": "作者建议将语音、渲染、剪辑与封面工具串联", "status": "source_claim", "evidence": "https://x.com/fengdu2077/status/2113980587480396063?s=12"},
    {"source": "xpost:2113980587480396063", "target": "repo:openbmb/voxcpm", "relation": "原帖列出并推荐", "status": "source_claim", "evidence": "https://x.com/fengdu2077/status/2113980587480396063?s=12"},
    {"source": "xpost:2113980587480396063", "target": "repo:timoncool/yue2-studio", "relation": "原帖列出并推荐", "status": "source_claim", "evidence": "https://x.com/fengdu2077/status/2113980587480396063?s=12"},
    {"source": "xpost:2113980587480396063", "target": "repo:barty-bart/motion-graphics", "relation": "原帖列出并推荐", "status": "source_claim", "evidence": "https://x.com/fengdu2077/status/2113980587480396063?s=12"},
    {"source": "xpost:2113980587480396063", "target": "repo:charlie947/motion-graphics-skills", "relation": "原帖列出并推荐", "status": "source_claim", "evidence": "https://x.com/fengdu2077/status/2113980587480396063?s=12"},
    {"source": "xpost:2113980587480396063", "target": "repo:howseen-ai/claude-motion-design", "relation": "原帖列出并推荐", "status": "source_claim", "evidence": "https://x.com/fengdu2077/status/2113980587480396063?s=12"},
    {"source": "xpost:2113980587480396063", "target": "repo:kajisho5/ffmpeg-skill", "relation": "原帖列出并推荐", "status": "source_claim", "evidence": "https://x.com/fengdu2077/status/2113980587480396063?s=12"},
    {"source": "xpost:2113980587480396063", "target": "repo:jakeschincariol/youtube-agent-skill", "relation": "原帖列出并推荐", "status": "source_claim", "evidence": "https://x.com/fengdu2077/status/2113980587480396063?s=12"},
    {"source": "xpost:2113980587480396063", "target": "repo:wheresryan22/anatomy", "relation": "原帖列出并推荐", "status": "source_claim", "evidence": "https://x.com/fengdu2077/status/2113980587480396063?s=12"},
    {"source": "xpost:2113980587480396063", "target": "repo:debpalash/voicestudio", "relation": "作者推荐用于语音环节", "status": "source_claim", "evidence": "https://x.com/fengdu2077/status/2113980587480396063?s=12"},
    {"source": "xpost:2113980587480396063", "target": "repo:heygen-com/hyperframes", "relation": "作者推荐用于视频渲染", "status": "source_claim", "evidence": "https://x.com/fengdu2077/status/2113980587480396063?s=12"},
    {"source": "xpost:2113980587480396063", "target": "repo:remotion-dev/skills", "relation": "作者列出该视频制作 Skill 项目", "status": "source_claim", "evidence": "https://x.com/fengdu2077/status/2113980587480396063?s=12"},
    {"source": "repo:openbmb/voxcpm", "target": "workflow:ai-video-multimedia-creation", "relation": "README 自述提供多语种语音合成与语音设计", "status": "source_claim", "evidence": "https://github.com/OpenBMB/VoxCPM/blob/cce58a5b59303c9bd63d12f23afe6a49a4a80c59/README.md"},
    {"source": "repo:timoncool/yue2-studio", "target": "workflow:ai-video-multimedia-creation", "relation": "README 自述提供歌曲生成与可编辑乐谱", "status": "source_claim", "evidence": "https://github.com/timoncool/YuE2-Studio/blob/6315448fadc54dc131d65b582963a4fb490765d1/README.md"},
    {"source": "repo:barty-bart/motion-graphics", "target": "workflow:ai-video-multimedia-creation", "relation": "README 自述提供视频 B-roll、抠像和动效制作 Skills", "status": "source_claim", "evidence": "https://github.com/Barty-Bart/motion-graphics/blob/3d83d987d658601d8a1269eb691622bdcd427335/README.md"},
    {"source": "repo:charlie947/motion-graphics-skills", "target": "workflow:ai-video-multimedia-creation", "relation": "README 自述提供动效视频创作 Skills", "status": "source_claim", "evidence": "https://github.com/charlie947/motion-graphics-skills/blob/229022ebca76972e119e36ada23a1648d51665ab/README.md"},
    {"source": "repo:howseen-ai/claude-motion-design", "target": "workflow:ai-video-multimedia-creation", "relation": "README 自述以 HTML、Playwright 和 FFmpeg 按帧渲染动效视频", "status": "source_claim", "evidence": "https://github.com/howseen-ai/claude-motion-design/blob/3d90d349ef3fdde9b7e89de4df4a2159c9e8697f/README.md"},
    {"source": "repo:kajisho5/ffmpeg-skill", "target": "workflow:ai-video-multimedia-creation", "relation": "README 自述提供本地视频剪辑、检查与交付工具", "status": "source_claim", "evidence": "https://github.com/kajisho5/ffmpeg-skill/blob/1ae1bdf1ca0adbb1606fbca493948b1bbb2f83ff/README.md"},
    {"source": "repo:jakeschincariol/youtube-agent-skill", "target": "workflow:ai-video-multimedia-creation", "relation": "README 自述提供频道脚本、包装和剪辑分析 Skills", "status": "source_claim", "evidence": "https://github.com/Jakeschincariol/youtube-agent-skill/blob/a2feb2104981a375ffd4f87ee04f4f5344ac43c6/README.md"},
    {"source": "repo:wheresryan22/anatomy", "target": "workflow:ai-video-multimedia-creation", "relation": "README 自述生成交互式技术插图和动画", "status": "source_claim", "evidence": "https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/README.md"}
  ]
}
```
