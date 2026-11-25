---
type: github
status: processed
created: 2026-11-25
record_kind: knowledge_card
card_id: muse2api
subcategory: AI 视频与动画制作
graph_include: true
summary: Muse2API 将 Muse.ai 网页端能力封装为自托管服务，提供 OpenAI 兼容的对话和图像接口，以及单独的视频任务 API。
key_points:
- 服务端以 Chromium/CDP 操作网页并管理多账号会话，另有浏览器扩展导入登录态。
- 图像编辑支持参考素材；视频任务可异步轮询，成片时长以 Muse.ai 上游结果为准。
- 仓库代码采用 MIT 许可；运行依赖 Muse.ai 账号和上游服务，README 要求遵守平台条款。
repositories:
- https://github.com/czg86389-hub/muse2api
archive_manifests:
- storage/repositories/czg86389-hub/muse2api/versions/7034398c22c7d409209ecefa575200307c08eb35/manifest.json
discovery_urls:
- https://github.com/czg86389-hub/muse2api
---

# Muse2API

## 项目要点

固定版本 README 将 Muse2API 描述为对 Muse.ai 网页能力的逆向封装。服务用 Python/FastAPI、无头 Chromium/CDP 和会话管理执行请求；文档区分 OpenAI 兼容的 Chat Completions/Responses、图像生成/编辑端点和单独的视频任务端点。浏览器扩展和 Tampermonkey 脚本用于导入账号登录态；服务另有管理面板和本地媒体库。

README 的多模态调用示例包含参考图片、视频、音频及文档素材；视频接口采用创建任务后轮询状态的方式。上游实际生成能力、可用时长和账号额度由 Muse.ai 返回。

## 限制

- 这是依赖 Muse.ai 网页端与账号会话的第三方封装，页面、会话或上游策略变化会影响兼容性。README 明确说明其为逆向工程项目，并要求用户遵守 Muse.ai 条款及适用法律。
- 固定版本中的 `LICENSE` 为 MIT；该许可覆盖仓库代码，不授予 Muse.ai 服务或其生成模型的权利。
- 本轮核对了固定版本文档和归档完整性，未在本机部署服务或验证上游账号、对话和生成请求。

## 来源

- Repository: https://github.com/czg86389-hub/muse2api
- Discovery URL: https://github.com/czg86389-hub/muse2api
- Capture record: `tools/2026-11-23-181153.md`
- Archived code: `storage/repositories/czg86389-hub/muse2api/`
- Commit: `7034398c22c7d409209ecefa575200307c08eb35`
- README: https://github.com/czg86389-hub/muse2api/blob/7034398c22c7d409209ecefa575200307c08eb35/README.md
- License: https://github.com/czg86389-hub/muse2api/blob/7034398c22c7d409209ecefa575200307c08eb35/LICENSE
- Checked: 2026-11-25
- Archive: complete, 75 paths; no submodules or LFS pointers.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:czg86389-hub/muse2api", "label": "Muse2API", "type": "project"},
    {"id": "service:muse-ai", "label": "Muse.ai", "type": "service"},
    {"id": "interface:openai-compatible-api", "label": "OpenAI 兼容 API", "type": "interface"}
  ],
  "edges": [
    {"source": "project:czg86389-hub/muse2api", "target": "service:muse-ai", "relation": "通过无头浏览器接入 Muse.ai 网页端", "status": "source_claim", "evidence": "https://github.com/czg86389-hub/muse2api/blob/7034398c22c7d409209ecefa575200307c08eb35/README.md"},
    {"source": "project:czg86389-hub/muse2api", "target": "interface:openai-compatible-api", "relation": "提供 OpenAI 兼容的对话和图像接口", "status": "source_claim", "evidence": "https://github.com/czg86389-hub/muse2api/blob/7034398c22c7d409209ecefa575200307c08eb35/README.md"}
  ]
}
```
