---
type: github
status: processed
created: 2026-11-05
record_kind: knowledge_card
card_id: claude-animated-shorts
subcategory: AI 视频与动画制作
graph_include: true
summary: claude-animated-shorts 是供 Claude Code 使用的 Remotion 技能，用 three.js 与本地渲染工具制作约一分钟的竖屏动画短片。
key_points:
- 流程不调用 AI 视频生成服务，主要产物由 three.js 场景和 Remotion 本地渲染。
- 项目要求 Node、Remotion、three.js、Python 和 ffmpeg，示例临时目录约 1.3 GB。
- 参考素材用于视觉风格，项目建议故事、角色和配音保持原创。
repositories:
- https://github.com/mromidev/claude-animated-shorts
archive_manifests:
- storage/repositories/mromidev/claude-animated-shorts/versions/e3b817b6afc6cd413466d43f11ba31209e034bbf/manifest.json
discovery_urls:
- https://github.com/mromidev/claude-animated-shorts
---

# Claude Animated Shorts：本地渲染的竖屏动画

## 项目要点

固定版本 README 提供 Claude Code 技能与 Remotion 示例，将短片制作拆为脚本、分镜、three.js 场景和渲染步骤；目标成片约 55–70 秒、竖屏格式。仓库含桥接示例、素材与风格参考，视频由 three.js 场景在 Remotion 中本地渲染，流程不依赖 AI 视频生成服务。

## 环境与限制

README 列出 Node、Remotion、three.js、Python 和 ffmpeg 等依赖；示例临时工作目录约占 1.3 GB。视觉参考用于借鉴风格，README 建议使用原创故事、角色与声音。上述流程和空间估计来自项目文档，本次未安装依赖或渲染视频。

## 许可

仓库声明 MIT 许可。

## 来源

- Repository: https://github.com/mromidev/claude-animated-shorts
- Discovery URL: https://github.com/mromidev/claude-animated-shorts
- Capture record: `tools/2026-11-03-111018.md`
- Archived code: `storage/repositories/mromidev/claude-animated-shorts/mirror.git`
- Commit: `e3b817b6afc6cd413466d43f11ba31209e034bbf`
- README: https://github.com/mromidev/claude-animated-shorts/blob/e3b817b6afc6cd413466d43f11ba31209e034bbf/README.md
- Archive manifest: `storage/repositories/mromidev/claude-animated-shorts/versions/e3b817b6afc6cd413466d43f11ba31209e034bbf/manifest.json`
- Checked: 2026-11-05; manifest reports a complete fixed-commit archive.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:mromidev/claude-animated-shorts","label":"Claude Animated Shorts","type":"project"},{"id":"capability:local-animated-short-rendering","label":"本地渲染竖屏动画","type":"capability"},{"id":"framework:remotion-threejs","label":"Remotion 与 three.js","type":"framework"}],"edges":[{"source":"project:mromidev/claude-animated-shorts","target":"capability:local-animated-short-rendering","relation":"README 描述使用 three.js 场景和 Remotion 制作短片","status":"source_claim","evidence":"https://github.com/mromidev/claude-animated-shorts/blob/e3b817b6afc6cd413466d43f11ba31209e034bbf/README.md"},{"source":"project:mromidev/claude-animated-shorts","target":"framework:remotion-threejs","relation":"README 的实现栈包括 Remotion 与 three.js","status":"source_claim","evidence":"https://github.com/mromidev/claude-animated-shorts/blob/e3b817b6afc6cd413466d43f11ba31209e034bbf/README.md"}]}
```
