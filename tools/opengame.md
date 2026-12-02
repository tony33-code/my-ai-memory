---
type: github
status: processed
created: 2026-11-26
record_kind: knowledge_card
card_id: opengame
subcategory: AI游戏与互动创作
graph_include: true
summary: OpenGame 将本地 coding agent、游戏创作工作台和可运行模板连在一起，支持创建、重混、验证和发布 HTML5 游戏。
key_points:
- 固定版本 README 列出 25 个可玩模板和 12 个游戏专用 MCP 工具，覆盖草稿创建、源码编辑、验证、模拟、试玩和本地发布。
- 安装指南建议浅克隆并跳过 LFS 自动下载；Tidebreaker 可直接运行，其他模板的二进制素材在用户选择或重混时按需获取。
- 模型网关按 BYOK 方式连接多模态服务，README 也列出程序化图像、纹理、音乐和音效等回退路径。
- 许可证文件为 Apache-2.0。
repositories:
- https://github.com/nexu-io/opengame
archive_manifests:
- storage/repositories/nexu-io/opengame/versions/e931a796aa3fa3cfca6481893c5441776faab7fe/evidence-manifest.json
partial_archive_manifest: storage/repositories/nexu-io/opengame/versions/e931a796aa3fa3cfca6481893c5441776faab7fe/manifest.json
discovery_urls:
- https://github.com/nexu-io/opengame
---

# OpenGame

## 项目要点

OpenGame 是本地 AI 游戏创作工作台。项目 README 介绍了 25 个可运行的 HTML5、Canvas 和 Three.js 游戏模板，支持在 Studio 中试玩、重混和调整美术风格。模板代码和设计说明可编辑；游戏逻辑与主题素材分开组织，方便在保留玩法的同时更换角色、画面和音乐。以上数量和工作流为固定版本的项目说明。

项目通过本地 stdio MCP 将 coding agent 接入 Studio。固定版本 README 列出 12 个游戏专用工具，涵盖草稿创建、项目读取、批量写入、校验、模拟、浏览器试玩、封面/预告片生成和本地发布。浏览和游玩已包含的游戏不要求连接 Agent；AI 辅助创作需要支持 stdio MCP 的本地 Agent。

多模态素材通过 Model Gateway 接入，使用者提供自己的服务凭据。README 同时列出程序化图像、纹理、音乐和音效生成路径。项目因此既能连接外部生成服务，也能用代码生成素材完成部分创作流程。

## 限制

本机没有安装或运行 OpenGame、Studio 或 MCP；本文记录固定 commit 的代码与文档说明，不代表已完成运行验收。安装指南要求 Node.js 26.11.1（CI 版本），而 package.json 声明 Node.js 22.18.0 及以上；需要自动截图和试玩时还需 Chrome/Chromium，视频预告片流程另需 FFmpeg/ffprobe。

本地归档采用部分 LFS 范围：固定 commit 的 Git 树与 README 已保存并通过 Git 对象连通性检查；51,241 个 LFS 对象中只保存了用户指定的 rea-dual-role.mp4，其余 51,240 个对象有意省略。项目安装指南本身建议首次跳过 LFS，并在选择模板时按需获取素材；因此这些未保存对象不妨碍按指南进行浅克隆和查看 Studio，但本地归档仍标记为不完整。

## 来源

- Repository: https://github.com/nexu-io/opengame
- Discovery URL: https://github.com/nexu-io/opengame
- Capture record: tools/2026-11-26-192021.md
- Archived code: storage/repositories/nexu-io/opengame/
- Commit: e931a796aa3fa3cfca6481893c5441776faab7fe
- README: https://github.com/nexu-io/opengame/blob/e931a796aa3fa3cfca6481893c5441776faab7fe/README.md
- Setup guide: https://github.com/nexu-io/opengame/blob/e931a796aa3fa3cfca6481893c5441776faab7fe/docs/opengame-setup.md
- Archive manifest: storage/repositories/nexu-io/opengame/versions/e931a796aa3fa3cfca6481893c5441776faab7fe/manifest.json
- Evidence selection manifest: storage/repositories/nexu-io/opengame/versions/e931a796aa3fa3cfca6481893c5441776faab7fe/evidence-manifest.json
- Archive scope: selected LFS object only; manifest complete=false
- Checked: 2026-12-02

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:nexu-io/opengame","label":"OpenGame","type":"project"},{"id":"protocol:local-stdio-mcp","label":"Local stdio MCP","type":"protocol"},{"id":"concept:playable-game-templates","label":"Playable game templates","type":"concept"},{"id":"storage:git-lfs-on-demand","label":"Git LFS on-demand assets","type":"concept"}],"edges":[{"source":"project:nexu-io/opengame","target":"concept:playable-game-templates","relation":"提供可试玩模板供用户重混与修改主题","status":"source_claim","evidence":"https://github.com/nexu-io/opengame/blob/e931a796aa3fa3cfca6481893c5441776faab7fe/README.md"},{"source":"project:nexu-io/opengame","target":"protocol:local-stdio-mcp","relation":"通过本地 stdio MCP 接入 coding agent 并提供游戏工作流工具","status":"source_claim","evidence":"https://github.com/nexu-io/opengame/blob/e931a796aa3fa3cfca6481893c5441776faab7fe/docs/opengame-setup.md"},{"source":"project:nexu-io/opengame","target":"storage:git-lfs-on-demand","relation":"将非默认模板素材放在 LFS 并按选中模板按需拉取","status":"source_claim","evidence":"https://github.com/nexu-io/opengame/blob/e931a796aa3fa3cfca6481893c5441776faab7fe/docs/opengame-setup.md"}]}
```

## Capture Provenance

- tools/2026-11-26-192021.md
