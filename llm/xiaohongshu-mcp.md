---
type: github
status: processed
created: 2026-12-09
record_kind: knowledge_card
card_id: xiaohongshu-mcp
subcategory: Agent 工具
graph_include: true
summary: xiaohongshu-mcp 把小红书内容搜索、读取和账号交互封装为 MCP 服务，功能依赖已登录的小红书会话。
key_points:
- 工具同时包含发布、评论、回复、点赞和收藏等写操作，并非只读采集端。
- 详情和互动操作需要笔记 ID 与 xsec_token；视频发布只接受本地文件。
- 仓库采用 Apache-2.0；部署指南建议启用 AUTH_TOKEN，noVNC 界面不得暴露公网。
repositories:
- https://github.com/xpzouying/xiaohongshu-mcp
archive_manifests:
- storage/repositories/xpzouying/xiaohongshu-mcp/versions/9d5ce63c38050aa8ffd0c56737563127e39b9f2f/manifest.json
discovery_urls:
- https://github.com/xpzouying/xiaohongshu-mcp
---

# xiaohongshu-mcp：小红书 MCP 服务

## 项目要点

固定版本 README 描述一个 Go 服务，通过 HTTP MCP 端点向 AI 客户端提供小红书工具。读取能力包括登录状态、首页推荐、关键词搜索、笔记详情与评论、用户主页；详情和互动操作使用 feed_id 或 user_id 配合 xsec_token。

同一套工具也可发布图文和视频、发表评论或回复、点赞/取消点赞、收藏/取消收藏。图文图片可使用 HTTP(S) 地址或本地路径；视频发布只接受本地视频文件。发布操作会使用账号登录状态。

## 部署与账号

仓库列出 Windows x64、Linux x64 和 macOS Apple Silicon 预编译程序，也提供 Go 源码和 Docker 部署。首次启动会下载约 150 MB 的无头浏览器；登录需先由用户完成并保存会话。默认 MCP 地址为本机 http://localhost:18060/mcp。

README 称服务默认不启用鉴权，部署时建议设置 AUTH_TOKEN。可选 noVNC 图形界面没有独立密码，项目要求只限本机或 SSH 转发访问，不要直接暴露公网。README 还提示，同一账号不要同时在其他网页端登录，以免当前会话失效。

## 限制与核实范围

仓库 LICENSE 为 Apache-2.0。功能、平台、登录行为和部署建议均来自固定版本文档；本轮未安装、运行或测试服务，也未核实小红书当前接口和账号限制。

## 来源

- Repository: https://github.com/xpzouying/xiaohongshu-mcp
- Fixed README: https://github.com/xpzouying/xiaohongshu-mcp/blob/9d5ce63c38050aa8ffd0c56737563127e39b9f2f/README.md
- License: https://github.com/xpzouying/xiaohongshu-mcp/blob/9d5ce63c38050aa8ffd0c56737563127e39b9f2f/LICENSE
- Discovery URL: https://github.com/xpzouying/xiaohongshu-mcp
- Capture record: llm/2026-12-09-040831.md
- Archived code: storage/repositories/xpzouying/xiaohongshu-mcp/
- Commit: 9d5ce63c38050aa8ffd0c56737563127e39b9f2f
- Archive: complete; no submodules or LFS objects. The mirror exceeded 100 MB, so only this fixed commit is retained.
- Checked: 2026-12-09

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id":"project:xpzouying/xiaohongshu-mcp","label":"xiaohongshu-mcp","type":"project"},
    {"id":"protocol:mcp","label":"Model Context Protocol","type":"protocol"},
    {"id":"platform:xiaohongshu","label":"小红书","type":"platform"},
    {"id":"capability:account-interaction","label":"登录态下的内容读取与互动","type":"capability"}
  ],
  "edges": [
    {"source":"project:xpzouying/xiaohongshu-mcp","target":"protocol:mcp","relation":"通过 HTTP MCP 端点向客户端提供工具","status":"source_claim","evidence":"https://github.com/xpzouying/xiaohongshu-mcp/blob/9d5ce63c38050aa8ffd0c56737563127e39b9f2f/README.md"},
    {"source":"project:xpzouying/xiaohongshu-mcp","target":"platform:xiaohongshu","relation":"提供小红书笔记搜索、读取、发布和互动工具","status":"source_claim","evidence":"https://github.com/xpzouying/xiaohongshu-mcp/blob/9d5ce63c38050aa8ffd0c56737563127e39b9f2f/README.md"},
    {"source":"project:xpzouying/xiaohongshu-mcp","target":"capability:account-interaction","relation":"工具调用依赖已登录账号，会话可用于写操作","status":"source_claim","evidence":"https://github.com/xpzouying/xiaohongshu-mcp/blob/9d5ce63c38050aa8ffd0c56737563127e39b9f2f/README.md"}
  ]
}
```
