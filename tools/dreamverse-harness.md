---
type: github
created: 2026-11-23
record_kind: knowledge_card
card_id: dreamverse-harness
subcategory: AI 视频与动画制作
summary: 用 agent 工作流组织角色、场景、视频镜头和时间线的本地 AI 影视制作工具，依赖 FastVideo 与对话模型服务。
key_points:
- FastVideo/FastH3 负责视频渲染；OpenAI 兼容端点运行 agent，项目把模型接入组织为提供方插件。
- 研究预览版会有不兼容变更；安全文件说明其可执行模型生成的代码与命令，并访问获准开放的资源。
- 固定版本示例的 FastH3 8-Step 使用 4 块 NVIDIA GPU，或 2 块显存各大于 80 GB 的 GPU。
repositories:
- https://github.com/fastvideo-project/dreamverse-harness
archive_manifests:
- storage/repositories/fastvideo-project/dreamverse-harness/versions/ec0ac62760e3b7b2ba058941eaf6a15c3a16a3cf/manifest.json
status: processed
graph_include: true
discovery_urls:
- https://github.com/fastvideo-project/dreamverse-harness
---

# DreamVerse Harness：agent 驱动的 AI 影视制作

## 项目要点

DreamVerse 从对话中的影片描述开始，协助拆分故事、设计角色和场景、逐镜头渲染，再将 take 放入时间线剪辑。角色、场景、镜头、时间线和模型目录通过插件组合；对话与画布的修改进入同一项目历史，可撤销、重做并比较被撤销的 take。[固定版本中文 README](https://github.com/fastvideo-project/dreamverse-harness/blob/ec0ac62760e3b7b2ba058941eaf6a15c3a16a3cf/README.zh.md)

## 部署条件

项目需要两个服务：通过 FastVideo 运行视频模型的渲染端，以及运行 agent 的 OpenAI 兼容对话端点。仓库示例还要求 Node.js 22.19+ 或 24+、pnpm 11.7.0、ffmpeg 和 ffprobe；FastH3 8-Step 配置使用 4 块 NVIDIA GPU，也支持 2 块显存各大于 80 GB 的 GPU。以上为固定版本文档给出的示例配置，不代表其他模型配置的最低要求。

## 风险与限制

- 项目声明为研究预览版，可能出现破坏性变更。
- [安全须知](https://github.com/fastvideo-project/dreamverse-harness/blob/ec0ac62760e3b7b2ba058941eaf6a15c3a16a3cf/SAFETY.zh.md)说明项目未经安全审计；模型输出可能执行代码与命令，第三方插件及获准的网络、进程、凭据和文件访问会影响宿主机。文档建议使用最小权限和一次性虚拟机、容器或专用环境，并在运行前检查插件与命令。
- README 仍写仓库为私有；本次检查时 GitHub 仓库元数据显示为公开，访问说明可能尚未更新。
- 本次核对了固定版本文档和安全须知，未运行软件或渲染流程。

## 许可

DreamVerse Harness 声明 MIT；第三方依赖许可证见仓库 `THIRD_PARTY_NOTICES.md`。

## 来源

- Repository: https://github.com/fastvideo-project/dreamverse-harness
- Discovery URL: https://github.com/fastvideo-project/dreamverse-harness
- Capture record: tools/2026-11-23-001229.md
- Archived code: storage/repositories/fastvideo-project/dreamverse-harness/
- Commit: ec0ac62760e3b7b2ba058941eaf6a15c3a16a3cf
- README: https://github.com/fastvideo-project/dreamverse-harness/blob/ec0ac62760e3b7b2ba058941eaf6a15c3a16a3cf/README.zh.md
- Safety: https://github.com/fastvideo-project/dreamverse-harness/blob/ec0ac62760e3b7b2ba058941eaf6a15c3a16a3cf/SAFETY.zh.md
- Archive manifest: storage/repositories/fastvideo-project/dreamverse-harness/versions/ec0ac62760e3b7b2ba058941eaf6a15c3a16a3cf/manifest.json
- Checked: 2026-11-23; complete fixed-commit shallow snapshot, 14,357 tree paths, no submodules or LFS objects; Git history is not retained.

## Knowledge Graph

 ```knowledge-graph
{"nodes":[{"id":"project:fastvideo-project/dreamverse-harness","label":"DreamVerse Harness","type":"project"},{"id":"service:fastvideo","label":"FastVideo","type":"service"},{"id":"model:fasth3","label":"FastH3","type":"model"},{"id":"capability:agent-video-production","label":"agent 视频制作工作流","type":"capability"}],"edges":[{"source":"project:fastvideo-project/dreamverse-harness","target":"service:fastvideo","relation":"README 描述由 FastVideo 服务渲染视频","status":"source_claim","evidence":"https://github.com/fastvideo-project/dreamverse-harness/blob/ec0ac62760e3b7b2ba058941eaf6a15c3a16a3cf/README.zh.md"},{"source":"service:fastvideo","target":"model:fasth3","relation":"README 的示例以 FastVideo 运行 FastH3","status":"source_claim","evidence":"https://github.com/fastvideo-project/dreamverse-harness/blob/ec0ac62760e3b7b2ba058941eaf6a15c3a16a3cf/README.zh.md"},{"source":"project:fastvideo-project/dreamverse-harness","target":"capability:agent-video-production","relation":"README 描述 agent 负责故事拆解、镜头生成与时间线编排","status":"source_claim","evidence":"https://github.com/fastvideo-project/dreamverse-harness/blob/ec0ac62760e3b7b2ba058941eaf6a15c3a16a3cf/README.zh.md"}]}
```
