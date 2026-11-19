---
type: github
status: processed
created: 2026-11-19
record_kind: knowledge_card
card_id: openmotion
subcategory: AI 视频与动画制作
graph_include: true
summary: 提供本地 Agent 可连接的视频创作 Studio 与 MCP，用于从参考视频或模板构建可编辑动效并导出 MP4。
key_points:
- 仓库安装是默认方式；安装 Skill 本身不会安装 Studio 或建立 MCP 连接，运行文档指定 Node.js 26.11.1。
- 采用 BYOA/BYOK 模式，视频模型与 Agent 凭据需由使用者提供。
- 固定 commit 的浅快照完整保留约 401 MB 镜像和 83 个 LFS 对象，未保留 Git 历史。
repositories:
- https://github.com/nexu-io/openmotion
archive_manifests:
- storage/repositories/nexu-io/openmotion/versions/51bcb2000621d5602729218d93e29e80eae9b96f/manifest.json
discovery_urls:
- https://github.com/nexu-io/openmotion
---

# OpenMotion

## 项目要点

OpenMotion 将视频重制、动效编辑和导出放在同一套本地 Studio 工作流中：Agent 可分析参考视频、重建镜头与转场，使用者再在 Studio 调整时间并导出 MP4。项目还定义了 Motion.md，用于记录镜头顺序、时长和转场；仓库附带模板库。以上是固定版本 README 的项目说明，尚未在本机安装或运行。

仓库安装是默认路径；README 另提供可选的已发布 npm 应用，并说明其版本可能落后于当前源码。单独安装 OpenMotion Skill 只复制指令，不会安装 Studio 或连接 MCP。源码安装文档使用 Node.js 26.11.1，步骤包括 `npm ci`、构建 Studio 和启动服务。依据固定版本 [README](https://github.com/nexu-io/openmotion/blob/51bcb2000621d5602729218d93e29e80eae9b96f/README.md) 与 [安装指南](https://github.com/nexu-io/openmotion/blob/51bcb2000621d5602729218d93e29e80eae9b96f/install.md)。

项目采用 BYOA/BYOK：连接本地 Agent，并由使用者提供模型/API 凭据。它的在线模型选项包括图像、视频、音乐和语音生成；实际可用能力取决于所选 Agent、提供方和凭据。依据固定版本 README 的模型与接入说明。

## 限制

固定版本 README 与源码安装文档提出 Node.js 26.11.1；本次只核实仓库文件和安装说明，没有在目标机安装、连接 Agent/MCP 或运行模型创作。仓库声明 [Apache-2.0 许可证](https://github.com/nexu-io/openmotion/blob/51bcb2000621d5602729218d93e29e80eae9b96f/LICENSE)。

## 来源

- Repository: https://github.com/nexu-io/openmotion
- Discovery URL: https://github.com/nexu-io/openmotion
- Capture record: `tools/2026-11-18-180307.md`
- Archived code: `storage/repositories/nexu-io/openmotion/`
- Commit: `51bcb2000621d5602729218d93e29e80eae9b96f`
- Archive manifest: `storage/repositories/nexu-io/openmotion/versions/51bcb2000621d5602729218d93e29e80eae9b96f/manifest.json`
- Archive mode: depth-1 Git snapshot; 83 LFS objects retained; no submodules
- Checked: 2026-11-19

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:nexu-io/openmotion", "label": "OpenMotion", "type": "project"},
    {"id": "format:motion-md", "label": "Motion.md", "type": "format"},
    {"id": "protocol:mcp", "label": "MCP", "type": "protocol"}
  ],
  "edges": [
    {"source": "project:nexu-io/openmotion", "target": "format:motion-md", "relation": "定义用于描述镜头顺序、时长和转场的 Markdown 格式", "status": "source_claim", "evidence": "https://github.com/nexu-io/openmotion/blob/51bcb2000621d5602729218d93e29e80eae9b96f/README.md"},
    {"source": "project:nexu-io/openmotion", "target": "protocol:mcp", "relation": "源码安装流程包含连接本地 Studio 的 MCP", "status": "source_claim", "evidence": "https://github.com/nexu-io/openmotion/blob/51bcb2000621d5602729218d93e29e80eae9b96f/install.md"}
  ]
}
```


## Capture Provenance

- `tools/2026-11-18-180317.md`
