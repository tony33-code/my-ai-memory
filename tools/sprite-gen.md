---
type: github
status: processed
created: 2026-11-06
record_kind: knowledge_card
card_id: sprite-gen
subcategory: AI 视频与动画制作
graph_include: true
summary: sprite-gen 是面向游戏素材的图像生成与处理 CLI/Agent 技能，可将静态图整理成透明精灵图集或动画循环。
key_points:
- 图集流程包含逐状态生成、透明帧提取、图集烘焙与可选人工策选；运行清单记录帧矩形、帧率和循环标记。
- 视频流程按运动状态从生成视频中切帧并选取循环；运动 QA 未通过的步行/奔跑循环仍标为实验性。
- 支持素材切片、调色、引擎导出及可选场景合成；生成质量需逐项检查，且视频生成需要用户自己的服务凭据。
repositories:
- https://github.com/aldegad/sprite-gen
archive_manifests:
- storage/repositories/aldegad/sprite-gen/versions/4f5ccd55c7cf06685a41f954acc1e476b7772ece/manifest.json
discovery_urls:
- https://github.com/aldegad/sprite-gen
---

# sprite-gen

## 项目要点

sprite-gen 同时提供 Codex/Claude 技能与 Python CLI，围绕两类工作流处理游戏素材：从单张基准图逐状态生成并烘焙透明图集，或从生成视频中提取各运动状态的透明循环。图集流程可输出机器可读的 `manifest.json.frame_layout`；另有切图、去背景、调色、引擎导出和可选场景合成功能。功能与命令见[固定版本中文 README](https://github.com/aldegad/sprite-gen/blob/4f5ccd55c7cf06685a41f954acc1e476b7772ece/README.zh-Hans.md)。

## 限制与许可

README 要求 Python 3.11+，基本安装依赖 Pillow 与 NumPy；视频流程还可能需要 ffmpeg、img2webp、RIFE 及用户自己的 Grok/ZCRE 等账号或密钥。图像生成可调用不同提供方，按所选提供方使用订阅或 API 计费凭据。README 将该版本标为 Apache-2.0。循环与图像输出仍需人工 QA；项目明确指出步行/奔跑循环只有通过运动 QA 后才算通过。本次未安装或运行项目。

## 来源

- Repository: https://github.com/aldegad/sprite-gen
- Discovery URL: https://github.com/aldegad/sprite-gen
- Capture record: `tools/2026-11-06-005215.md`
- Archived code: `storage/repositories/aldegad/sprite-gen/mirror.git`
- Commit: `4f5ccd55c7cf06685a41f954acc1e476b7772ece`
- README: https://github.com/aldegad/sprite-gen/blob/4f5ccd55c7cf06685a41f954acc1e476b7772ece/README.zh-Hans.md
- Archive manifest: `storage/repositories/aldegad/sprite-gen/versions/4f5ccd55c7cf06685a41f954acc1e476b7772ece/manifest.json`
- Checked: 2026-11-06; archive manifest is complete with no warnings; no submodules reported.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:aldegad/sprite-gen","label":"sprite-gen","type":"project"},{"id":"capability:game-sprite-pipeline","label":"游戏精灵素材流水线","type":"capability"},{"id":"capability:transparent-animation-loop","label":"透明动画循环","type":"capability"}],"edges":[{"source":"project:aldegad/sprite-gen","target":"capability:game-sprite-pipeline","relation":"README 描述从静态图生成透明帧并烘焙游戏图集","status":"source_claim","evidence":"https://github.com/aldegad/sprite-gen/blob/4f5ccd55c7cf06685a41f954acc1e476b7772ece/README.zh-Hans.md"},{"source":"project:aldegad/sprite-gen","target":"capability:transparent-animation-loop","relation":"README 描述从视频提取各运动状态的透明循环","status":"source_claim","evidence":"https://github.com/aldegad/sprite-gen/blob/4f5ccd55c7cf06685a41f954acc1e476b7772ece/README.zh-Hans.md"}]}
```
