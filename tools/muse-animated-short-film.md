---
type: github
created: 2026-11-23
record_kind: knowledge_card
card_id: muse-animated-short-film
subcategory: AI 视频与动画制作
summary: 把 Muse AI 用作动画短片制作 agent 的技能包，从故事构思推进到镜头、配音和最终 MP4。
key_points:
- 开始前必须确认时长、语言和横竖画幅；分阶段审阅角色设定、故事圣经、关键帧、视频、配音与成片。
- 工作流要求角色表先于其他图像/视频参考，且相邻镜头共用边界关键帧以维持连续性。
- 最终输出契约包括 24 fps 视频，并用 ffprobe 核对画幅和时长；README 称示例片为 8 场景。
repositories:
- https://github.com/sonlovinbot-team/muse-animated-short-film
archive_manifests:
- storage/repositories/sonlovinbot-team/muse-animated-short-film/versions/72561de52eb8e9ee240f5f79d0485e8d584912a8/manifest.json
status: processed
graph_include: true
discovery_urls:
- https://github.com/sonlovinbot-team/Muse-animated-short-film
---

# Muse Animated Short Film：Muse AI 短片流程技能

## 项目要点

这是供 Muse AI 读取的短片制作技能包，不是独立的视频生成器。技能先要求用户确认目标时长、语言和 16:9/9:16 画幅，再依次生成角色表、Story Bible、关键帧、逐场景 mega prompt、视频、旁白和剪辑成片。工作流要求角色表作为后续生成的首要参考，锁定画幅，并让前一场最后一帧与后一场第一帧一致。主要操作规则见固定版本 [`SKILL.md`](https://github.com/sonlovinbot-team/muse-animated-short-film/blob/72561de52eb8e9ee240f5f79d0485e8d584912a8/SKILL.md)。

## 输出与核对

技能的输出契约要求保留 STORY、角色表、关键帧、逐场景提示词、视频和配音素材，并生成最终 MP4；要求用 ffprobe 核对画幅、24 fps 与总时长。README 将示例 The Last Lantern 描述为 8 场景项目，并称流程已用于该项目；该作者报告未在本次运行中独立复现。

## 使用条件与许可

使用时需可访问 Muse AI，并按阶段审核生成结果；最终拼接、音频混合使用 ffmpeg。仓库声明 MIT，并建议再分享时署名作者。

## 来源

- Repository: https://github.com/sonlovinbot-team/muse-animated-short-film
- Discovery URL: https://github.com/sonlovinbot-team/Muse-animated-short-film
- Capture record: tools/2026-11-23-005622.md
- Archived code: storage/repositories/sonlovinbot-team/muse-animated-short-film/
- Commit: 72561de52eb8e9ee240f5f79d0485e8d584912a8
- README: https://github.com/sonlovinbot-team/muse-animated-short-film/blob/72561de52eb8e9ee240f5f79d0485e8d584912a8/README.md
- Skill: https://github.com/sonlovinbot-team/muse-animated-short-film/blob/72561de52eb8e9ee240f5f79d0485e8d584912a8/SKILL.md
- Archive manifest: storage/repositories/sonlovinbot-team/muse-animated-short-film/versions/72561de52eb8e9ee240f5f79d0485e8d584912a8/manifest.json
- Checked: 2026-11-23; manifest complete, 32 tree paths, no submodules.

## Knowledge Graph

 ```knowledge-graph
{"nodes":[{"id":"project:sonlovinbot-team/muse-animated-short-film","label":"Muse Animated Short Film","type":"project"},{"id":"skill:short-film-pipeline","label":"短片制作流程技能","type":"skill"},{"id":"service:muse-ai","label":"Muse AI","type":"service"},{"id":"tool:ffmpeg","label":"ffmpeg","type":"tool"}],"edges":[{"source":"project:sonlovinbot-team/muse-animated-short-film","target":"service:muse-ai","relation":"SKILL.md 将 Muse AI 指定为执行短片生成的 agent 平台","status":"source_claim","evidence":"https://github.com/sonlovinbot-team/muse-animated-short-film/blob/72561de52eb8e9ee240f5f79d0485e8d584912a8/SKILL.md"},{"source":"skill:short-film-pipeline","target":"tool:ffmpeg","relation":"README 将 ffmpeg 用于拼接视频并混合旁白","status":"source_claim","evidence":"https://github.com/sonlovinbot-team/muse-animated-short-film/blob/72561de52eb8e9ee240f5f79d0485e8d584912a8/README.md"}]}
```
