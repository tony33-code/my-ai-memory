---
type: github
status: processed
created: 2026-11-29
record_kind: knowledge_card
card_id: cobalt-media-downloader
subcategory: 内容运营与创作者工具
graph_include: true
summary: Cobalt 提供媒体下载 API 与网页前端，支持从多个公开平台获取媒体。
key_points:
- 固定版本 API 文档列出 Bilibili、Bluesky、Instagram、TikTok、X、YouTube 等服务；视频、音频与元数据能力因平台而异。
- 自托管 API 要求设置 API_URL，前端要求 WEB_DEFAULT_API；项目建议用 Docker Compose 部署。
- API 与前端分别采用 AGPL-3.0、CC-BY-NC-SA-4.0；项目品牌和吉祥物资产另有版权限制。
repositories:
- https://github.com/imputnet/cobalt
archive_manifests:
- storage/repositories/imputnet/cobalt/versions/a636575b09de1fc55d9b8cd98cac88f5f2f16b42/manifest.json
discovery_urls:
- https://github.com/imputnet/cobalt
---

# Cobalt：媒体下载 API 与网页前端

## 项目要点

项目 README 将 Cobalt 描述为媒体下载器；仓库包含处理 API、静态网页前端和相关软件包。API 使用 Express.js，前端使用 SvelteKit 与 Vite。固定 commit 的 API 文档列出 Bilibili、Bluesky、Instagram、TikTok、X、YouTube 等服务，并分别列出视频、音频、元数据和文件名能力；项目说明服务列表会变化，各平台支持的功能不同。[项目 README](https://github.com/imputnet/cobalt/blob/a636575b09de1fc55d9b8cd98cac88f5f2f16b42/README.md)；[API README](https://github.com/imputnet/cobalt/blob/a636575b09de1fc55d9b8cd98cac88f5f2f16b42/api/README.md)

项目 API README 表示当前没有公开预托管 API，并建议自行部署；部署指南推荐 Docker Compose。自托管时 API 必须配置 `API_URL`，网页前端必须配置 `WEB_DEFAULT_API`。若实例面向公网，项目建议使用反向代理，并以 Cloudflare Turnstile 或 API key 防止滥用；默认情况下 API key 是附加认证，设置 `API_AUTH_REQUIRED=1` 后才会强制请求认证。[部署指南](https://github.com/imputnet/cobalt/blob/a636575b09de1fc55d9b8cd98cac88f5f2f16b42/docs/run-an-instance.md)；[实例防护](https://github.com/imputnet/cobalt/blob/a636575b09de1fc55d9b8cd98cac88f5f2f16b42/docs/protect-an-instance.md)；[前端配置](https://github.com/imputnet/cobalt/blob/a636575b09de1fc55d9b8cd98cac88f5f2f16b42/web/README.md)

## 限制

项目文档称其处理免费且公开可访问的内容；需要登录才能查看的公开内容可通过实例配置 cookies。API README 提醒 X 下载受平台管理变化影响，可能不稳定。以上能力与部署要求均为固定版本文档声明，本次完成了代码归档与文档核对，未部署运行服务。[API README](https://github.com/imputnet/cobalt/blob/a636575b09de1fc55d9b8cd98cac88f5f2f16b42/api/README.md)；[部署指南](https://github.com/imputnet/cobalt/blob/a636575b09de1fc55d9b8cd98cac88f5f2f16b42/docs/run-an-instance.md)

## 来源

- Repository: https://github.com/imputnet/cobalt
- Discovery URL: https://github.com/imputnet/cobalt
- Capture record: `tools/2026-11-29-002524.md`
- Archived code: `storage/repositories/imputnet/cobalt/`
- Commit: `a636575b09de1fc55d9b8cd98cac88f5f2f16b42`
- API license declared by README: AGPL-3.0
- Web license declared by README: CC-BY-NC-SA-4.0; branding and mascot assets have separate copyright restrictions
- Archive manifest: `storage/repositories/imputnet/cobalt/versions/a636575b09de1fc55d9b8cd98cac88f5f2f16b42/manifest.json`
- Checked: 2026-11-29

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:imputnet/cobalt","label":"Cobalt","type":"project"},{"id":"component:cobalt-api","label":"Cobalt API","type":"software_component"},{"id":"component:cobalt-web","label":"Cobalt Web","type":"software_component"},{"id":"capability:public-media-download","label":"公开媒体链接下载","type":"capability"}],"edges":[{"source":"project:imputnet/cobalt","target":"component:cobalt-api","relation":"项目 monorepo 包含 API","status":"source_claim","evidence":"https://github.com/imputnet/cobalt/blob/a636575b09de1fc55d9b8cd98cac88f5f2f16b42/README.md"},{"source":"project:imputnet/cobalt","target":"component:cobalt-web","relation":"项目 monorepo 包含网页前端","status":"source_claim","evidence":"https://github.com/imputnet/cobalt/blob/a636575b09de1fc55d9b8cd98cac88f5f2f16b42/README.md"},{"source":"component:cobalt-api","target":"capability:public-media-download","relation":"API 文档列出多个媒体服务且说明平台能力不同","status":"source_claim","evidence":"https://github.com/imputnet/cobalt/blob/a636575b09de1fc55d9b8cd98cac88f5f2f16b42/api/README.md"}]}
```
