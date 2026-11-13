---
type: github
status: processed
created: 2026-10-25
record_kind: knowledge_card
card_id: open-source-video-workflow-roundup
subcategory: AI 视频与动画制作
graph_include: true
summary: "这条 X 帖汇集语音生成、代码动画、剪辑、频道运营与技术插图工具，并提出组合使用建议；项目间互通尚未验证。"
key_points:
- X 帖列出 11 个仓库；8 个为本次新归档，VoiceStudio、HyperFrames 和 Remotion Skills 复用已有卡片及代码归档。
- 帖子建议的 VoiceStudio→HyperFrames→FFmpeg→Anatomy 组合未做互通测试，仍需核对数据格式、费用和许可。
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

## 内容定位

这张卡汇总一条 X 帖中推荐的多个语音、动画、剪辑、频道运营和技术插图项目，不是一个统一软件。作者建议按“语音—渲染—剪辑—封面”组合使用；选定需要的环节后分别安装对应仓库，再人工检查接口、格式、费用和许可，项目间是否能直接互通尚未验证。

## 核实结果

原帖建议按“语音—渲染—剪辑—封面”组合使用。8 个仓库是本次新增核对，VoiceStudio、HyperFrames 和 Remotion Skills 复用已有卡片。

| 项目 | 用途与限制 |
| --- | --- |
| [VoiceStudio](https://github.com/debpalash/VoiceStudio) | 复用已有的语音克隆与视频处理卡。 |
| [VoxCPM](https://github.com/OpenBMB/VoxCPM) | 多语种语音生成；VoxCPM2 还支持语音设计与克隆。安装需要 Python、PyTorch 和 CUDA。 |
| [YuE2-Studio](https://github.com/timoncool/YuE2-Studio) | 桌面歌曲创作和可编辑乐谱；Windows x64 与 NVIDIA 6 GB 显存为列出的条件，AMD/Intel Vulkan 仍属实验支持。 |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | 复用已有视频制作 Skills 卡片。 |
| [Barty-Bart/motion-graphics](https://github.com/Barty-Bart/motion-graphics) | 6 个剪辑 Skills，覆盖 B-roll、抠像、产品演示、短宣传片和音效。 |
| [Charlie Motion Graphics Skills](https://github.com/charlie947/motion-graphics-skills) | 覆盖品牌、脚本、动效、动画和导出；仓库对 Skill 数量分别写 15 个和 14 个。 |
| [Claude Motion Design](https://github.com/howseen-ai/claude-motion-design) | 用 HTML、Playwright 和 FFmpeg 按时间线渲染视频，需要 Python 包和 Chromium。 |
| [Remotion Skills](https://github.com/remotion-dev/skills) | 复用已有视频制作 Skills 卡片。 |
| [FFmpeg Skill](https://github.com/kajisho5/ffmpeg-skill) | 本地 FFmpeg/FFprobe 工具工作流，包含探测、编辑、检查与交付。 |
| [YouTube Agent Skill](https://github.com/Jakeschincariol/youtube-agent-skill) | 频道运营 Skills；内容仍由用户自行发布。 |
| [Anatomy](https://github.com/wheresryan22/anatomy) | 生成交互式等距技术插图，可输出 SVG、WebGL 或 3D；3D 功能标为 beta，开发需要 Node.js 和 Chromium。 |

功能和依赖来自各项目固定版本文档，均未在本机运行；VoxCPM 和 YuE2-Studio 的生成质量与性能未复现。各工具需要分别安装，输入输出流程也不同。
- 观察：Charlie Motion Graphics Skills 的 README 同时出现“15 个 Skills”和“14 个 Skills 的有序流程”两种口径；记录两种口径，未推断是否有缺失或重复项。
- 帖主对各仓库角色的推荐属于来源观点，不能据此断言工具效果、质量、免费条件或商业可行性。

## 相关项目

- [VoiceStudio](tools/voicestudio.md)：复用既有语音及视频处理卡。
- [Codex 视频制作 Skills 清单与 SaaS 服务工作流](tools/ai-video-production-skills-saas-workflow.md)：复用 HyperFrames 与 Remotion Skills 的归档核对，并与既有视频工具清单关联。

## 来源

- Discovery URL: https://x.com/fengdu2077/status/2113980587480396063?s=12
- Capture record: tools/2026-10-25-231712.md
- Checked: 2026-10-28
- Access: 已读取推文正文和链接；已按固定 commit 读取本次 8 个仓库的 README
- Archived code: 8 个新仓库均保存固定 commit 代码快照；3 个已归档项目复用既有快照
- Commit details: 各仓库固定 commit 与本地 manifest 见下表及 front matter
- Archive history: YuE2-Studio 仅保留固定 commit 的浅快照；其余 7 个新仓库保留了 Git 历史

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
