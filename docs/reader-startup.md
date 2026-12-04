# 知识库阅览与更新

## 启动

```powershell
# 快速打开已准备的知识库副本
.\start.cmd

# 显式运行资料校验、归档恢复、图谱和 LightRAG 更新，并准备新的阅览副本
.\start.cmd update

# 停止阅览、更新服务和 LightRAG
.\start.cmd stop
```

`start.cmd` 只校验本机阅读快照并启动阅览网页，不连接 Docker、不恢复归档、不重建索引。没有可用快照时，先运行 `scripts/memory.py reader prepare`，或显式执行 `start.cmd update`。

阅览网页固定在 `http://127.0.0.1:8763`。资料更新服务只监听本机 `127.0.0.1:8762`，不提供网页；远程访问仍只通过 Tailscale Serve 暴露 8763，不使用 Funnel 或 `0.0.0.0`。`start.cmd stop` 是统一停止入口。

`start.cmd update` 完成索引后会校验并切换新的本机阅读快照，并确保 `127.0.0.1:8763` 阅览服务可用；服务已退出时会自动启动。快照准备失败时保留上一份有效快照。Inbox 按 [内容工作流](content-workflow.md) 处理。

## 阅读状态与删除

阅读页显式写入的已读/未读、卡片移入回收站、恢复和永久清理请求，使用 `storage/state/events/` 中的统一生命周期事件。删除卡片和永久清理均需二次确认。事件到达更新服务后，按稳定 `card_id` 定位当前卡片版本并自动进入既有事务队列；不会因卡片版本变化而转人工复核。恢复会校验原位置并通过现有恢复事务重建图谱与完整 LightRAG 索引；原位置冲突时停止且不覆盖。永久清理保持终态。已知删除事件到达阅览端后立即屏蔽对应卡片；未收到事件的离线设备仍可能保留旧副本。

更新事务保留来源共享判断、关联引用清理、图谱与完整 LightRAG 索引校验、回滚和持久回执。状态事件和设备回执可随现有 `storage/state/` 同步；锁、运行队列和 `storage/trash/` 不同步。跨设备结果以各设备回执为准。

## 阅读副本

```powershell
.\.venv\Scripts\python.exe scripts/memory.py reader status
.\.venv\Scripts\python.exe scripts/memory.py reader prepare
.\.venv\Scripts\python.exe scripts/memory.py reader start
```

`reader prepare` 将正式卡片、图谱和已归档来源复制到 `storage/read-releases/`，校验后原子切换活动快照；不抓取网络、不处理 Inbox、不建索引、不提交或推送 Git。`reader start` 在前台启动同一个网页和只读查询 API，Ctrl+C 停止。

本机浏览与文字筛选使用快照，不依赖 LightRAG。语义搜索要求 LightRAG 活动索引与快照的卡片路径、SHA 和 revision 相符；不匹配时不自动重建索引。

## 详细笔记

- 在卡片详情点击「生成详细笔记」，或将阅读状态筛选为「已读」，勾选 2–8 张卡片后点击「合成主题笔记」。可填写关注点，用于决定笔记的主题和侧重。
- 选「立即生成」当场查看草稿，或选「处理 Inbox 时生成」持久保存请求。每日 Inbox 任务调用 `scripts/memory.py notes process`，从当前阅读快照生成草稿，失败项保留到下轮。
- 生成通过本机已登录的 Codex CLI 处理关注点、所选卡片和快照内的文本归档。GitHub 项目补充本机归档固定版本的相关代码和设计文档摘录。生成阶段按本机归档取材，图片、视频和 PDF 附件不直接输入模型。调用 Codex 需要网络连接。
- 立即生成与排队生成共用[笔记写作 Skill](../.agents/skills/my-ai-memory-notes/SKILL.md)。正文沿用 Medium 式长文排版，技术项目优先讲原理、实现和取舍。配图优先使用来源可核对的技术原图，或根据证据用本机 `diagram-design` 配色绘制静态 SVG。之前保存的 Mermaid 流程图会继续显示。
- 「我的笔记」列表支持查看排队状态、阅读正文和打开来源。草稿可预览、编辑和保存，也可在详情点击「删除笔记」并再次确认。删除排队项会取消生成，删除标记会同步到另一台设备。
- 笔记和队列保存在 `storage/state/notes/`，随 [统一状态文件夹](reading-state-sync.md) 同步。阅览服务启动时复制旧 `storage/notes/` 笔记到此目录，保留原文件。两台机器使用同一版本代码，Inbox 自动生成只在指定设备运行。
- 来源卡片进入回收站时隐藏相关笔记，恢复后可继续打开。来源永久清理时发布对应笔记的删除标记。

## 私有远程访问

统一阅览网页只监听 `127.0.0.1:8763`。远程访问通过 Tailscale Serve HTTPS 代理，并校验本机 `storage/runtime/reader-access.json` 中的准确 `serve_host` 和 `allowed_users`。配置格式：

```json
{
  "schema_version": 1,
  "serve_host": "device.tailnet.ts.net",
  "allowed_users": ["user@example.com"]
}
```

先启动阅览，再运行 `tailscale serve --bg 8763`。应用要求 Tailscale 注入的用户身份和匹配的 HTTPS Origin；普通 Tailscale IP 上的 HTTP 请求不开放。

## 阅读 API 与 MCP

| 请求 | 功能 |
| --- | --- |
| `GET /api/v1/status` | 阅读快照状态 |
| `GET /api/v1/cards` | 搜索、分类和分页 |
| `GET /api/v1/cards/{card_id}` | 卡片和来源信息 |
| `GET /api/v1/graph` | 图谱节点和关系 |
| `GET /api/v1/sources/{source_id}` | 快照中的归档来源 |
| `POST /api/v1/search` | LightRAG 只读检索 |
| `POST /api/v1/notes/generate` | 按所选卡片与关注点生成详细笔记草稿 |
| `POST /api/v1/notes/queue` | 将选材与关注点加入 Inbox 笔记队列 |
| `POST /api/v1/notes/delete` | 删除指定笔记或取消排队，并同步删除标记 |
| `GET /api/v1/notes`、`POST /api/v1/notes` | 列出及保存笔记 |
| `GET/POST /api/v1/reading-state` | 读取或显式修改已读状态 |
| `POST /api/v1/delete-request` | 提交移入回收站、恢复或永久清理请求 |

独立只读 MCP 使用 `scripts/register-mcp.ps1 -Role reader`。它提供知识状态、卡片列表/读取、归档正文、搜索和阅读状态工具；删除请求只通过阅览网页执行。
