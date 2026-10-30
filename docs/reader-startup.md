# 阅读快照与只读 API：首阶段使用说明

当前分支实现 P1 的本机只读快照与 API。浏览器只有一个入口：`start.cmd` 启动的 `http://127.0.0.1:8762`，同时提供知识阅览、删除、回收站、恢复和清理。8763 服务仅保留只读快照 API/MCP；本机打开它的根路径会跳转到 8762，远程请求不会得到第二套网页或生产管理接口。本阶段没有实现远端生产权、跨机删除记录和自动版本分发；不能据此将两台设备同时开始生产。

## 准备阅读副本

在已完成仓库预检、卡片整理和来源归档的电脑上，显式运行：

```powershell
.\.venv\Scripts\python.exe scripts/memory.py reader prepare
```

这一步使用正式卡片和经过校验的图关系，在 `storage/read-releases/<snapshot_id>/` 生成独立文件副本，校验后原子更新本机 `active.json`。包含正式卡片、已归档 README、网页正文/HTML 及 X 附件。Git 仓库镜像不复制到阅读快照；完整代码仍保存在现有固定 commit 归档中。

准备快照不抓取网络、不处理 Inbox、不调用生成模型、不启动 Docker、不重建 LightRAG、不提交或推送 Git。源卡片、原始归档和现有 100,000,000 字节镜像历史策略保持现状。准备失败保留上一份活动快照并清理本次候选；大来源文件按流校验和复制，不能把 100 MB 历史阈值当作附件或快照截断上限。

返回 `status=ready` 只表示本机浏览副本已准备，不表示语义索引已经就绪、版本已远程发布或另一台已经同步。结果明确返回 `index_built=false`、`remote_published=false`。

## 启动和停止

```powershell
.\.venv\Scripts\python.exe scripts/memory.py reader status
.\.venv\Scripts\python.exe scripts/memory.py reader start
```

也可以双击根目录 `reader.cmd`，启动 `http://127.0.0.1:8763` 的只读快照 API。若在本机浏览器访问该服务根路径，会跳转到统一管理阅览页 `http://127.0.0.1:8762`；先运行 `start.cmd` 才能使用删除和回收站。`reader.cmd` 程序前台运行，Ctrl+C 停止；不自动打开浏览器、不拉取 Git、不下载模型或恢复归档。首次 Python 环境安装仍通过已有 `scripts/setup.ps1` 完成。

浏览与本地文本筛选不需要 LightRAG 在线。语义查询需要已启动的 LightRAG/Ollama，且索引处于 processed、卡片路径和 SHA 集合与阅读快照完全一致。查询会携带预期 revision；适配层在同一锁内执行版本检查、查询与来源映射。索引不匹配、查询过程中切换版本或生成禁用标志不正确时拒绝返回结果，不会悄悄建索引。

8763 的 HTTP 服务不提供修改卡片、回收站、队列或关闭其他服务的接口；原文只允许通过快照声明的 source_id 读取。删除、恢复和清理只由 8762 的本机生产管理服务执行，并沿用现有校验、二次确认、事务队列和索引核验。归档 HTML 使用 sandbox CSP，与阅览站点的脚本权限隔离。

## 通过 Tailscale 私有访问

只读 API 默认监听 `127.0.0.1:8763`。需要远程访问 API 时，使用 Tailscale Serve 作为 HTTPS 反向代理，不要改成监听 `0.0.0.0`，也不要使用会公开到互联网的 Funnel。服务读取 `storage/runtime/reader-access.json`，只接受其中指定的 `serve_host` 和 `allowed_users`；这份配置是本机文件，不进入 Git 或状态同步目录。请求还必须经过本机 loopback 代理并携带 Tailscale Serve 注入的 `Tailscale-User-Login` 身份头；外部 POST 请求必须带匹配的 HTTPS Origin。

配置内容示例：

```json
{
  "schema_version": 1,
  "serve_host": "tony.tailaae01c.ts.net",
  "allowed_users": ["fh592556555@gmail.com"]
}
```

先启动本机只读 API，再运行 `tailscale serve --bg 8763`，按输出中的 HTTPS MagicDNS 地址访问 API，并用 `tailscale serve status` 查看代理状态。Tailscale 访问策略仍应限制到可信设备；应用身份白名单作为第二道限制。普通 `http://100.x.y.z:8763` 不开放。阅览网页和删除管理仍只由本机 8762 服务提供，不经远程 API 代理开放。

## 只读 API

| 请求 | 功能 |
| --- | --- |
| `GET /api/v1/status` | 本机阅读状态；不检查网络索引、不触发生产 |
| `GET /api/v1/cards?q=关键词&category=tools&page=1&page_size=20` | 文字筛选、分类和分页；每页 1–100 |
| `GET /api/v1/cards/{card_id}` | 卡片、来源列表和快照 ID |
| `GET /api/v1/graph` | 快照的节点、关系和证据 |
| `GET /source/{category}/{name}.md` | 快照中的正式 Markdown |
| `GET /api/v1/sources/{source_id}` | 快照中独立保存的来源/附件 |
| `POST /api/v1/search` | 只读 LightRAG 检索；JSON 参数 query/high_level_keywords/low_level_keywords/top_k |

参数继承原有限制：query 1–2,000 字符，高低层关键词各最多 30，top_k 1–50（默认 10），快照最多 1,000 张卡片，卡片及 MCP 文本读取最多 2,000,000 字节。附件不通过 MCP 文本工具读取。HTTP 大附件按块传输，但首阶段未实现 Range 请求和远程文件同步。

## 独立只读 MCP

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/register-mcp.ps1 -Role reader
```

这会显式注册 `my_ai_memory_reader`，重新打开 Codex 聊天后生效。默认 `-Role producer` 仍注册原有 `my_ai_memory`，不会移除现有注册。资料只读工具为 knowledge_status、list_knowledge_cards、read_knowledge_card、read_archived_text、search_knowledge；卡片列表分页返回标题与路径摘要，正文按需通过 read_knowledge_card 读取。另提供 get_reading_states 与 set_reading_state，仅用于个人已读/未读记录，不改资料。没有 Inbox、归档、finish、sync、删除等工具。使用阅读角色不自动将现有会话切换到新服务。

个人状态例外使用 `GET/POST /api/v1/reading-state`；只有显式标记才写入，读取与检索不会写入。多设备事件合并、旧 localStorage 导入与同步配置见 [阅读状态同步](reading-state-sync.md)。双机生产协调仍未实现。

专用消费环境只注册 reader。若同一 Agent 同时拥有原生产 MCP，它仍可通过那个独立服务写入；reader 角色不能收回其他服务的权限。

## 删除、修改与当前阶段的限制

统一状态层已持久记录生命周期，读取前先屏蔽已知删除/清理，再核对快照正式卡片的当前 SHA。任何一张发生修改或删除，整个旧快照返回 unavailable/HTTP 503，等待显式重新 prepare。这仍是保守措施，不代表最终设计的跨机 release 发布与连续阅读已经实现。生产管理服务负责通过原事务队列应用接收状态；独立阅读服务不会执行生产事务。

快照文件和来源也经过清单哈希校验；已删除卡片的旧网址不能仅凭 source_id 继续读取。现有管理服务执行永久清理时，在确认活动 LightRAG 已排除目标后，同时删除包含目标卡片的阅读快照，并保留不相关快照和正式共享来源。如果活动阅读指针仍指向一个已经失效的待清理快照，会先撤销指针。已恢复/仍存在的正式卡片会阻止这项清理。

这些措施不保证撤回已经传到浏览器、外部 Agent 或其他设备的正文，也不覆盖 Git 历史、跨机离线副本及仍在传输的请求。P2/P3 需要继续实现统一发布版本、删除屏蔽记录、恢复授权链、设备确认及双机生产切换。

当前服务只绑定 loopback。远程 HTTP 仅接受本机配置中精确允许的 Tailscale Serve 主机名和用户身份。Muse 云电脑是否处于允许的 tailnet 身份和访问策略范围内，仍需单独确认；这不表示任意外部 Agent 都能访问。

## 验证方式

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s scripts/tests -v
```

测试在临时目录和临时 HTTP 端口执行，不删除真实资料，不向 GitHub 写入，也不要求启动 Docker。覆盖快照原子切换失败、来源独立副本、篡改、卡片增改删可见性、只读工具集合、HTTP 写接口拒绝、HTML 隔离、原有永久清理对新副本的覆盖、索引版本匹配及历史裁剪阈值。模拟索引响应的测试不等同真实嵌入/检索或双机端到端验证。

2026-10-29 本机已通过 28 项测试，并从现有资料生成 62 张卡片、1,680 个来源文件的独立浏览副本。临时 HTTP 服务的状态、目录、网页和图谱接口实际返回成功；现有运行中 LightRAG 的真实检索响应通过版本和 generation_enabled=false 检查。新增适配层的 revision 拒绝及并发切换逻辑通过隔离执行真实处理函数的测试验证，尚未通过重启现有生产容器做部署验收。未完成两台真实设备或 Muse 云电脑验收。
