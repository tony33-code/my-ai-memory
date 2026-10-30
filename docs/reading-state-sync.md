# 统一状态同步：网页、Agent 与双机

2026-10-30 已接入统一事件存储、阅读适配、删除/恢复/清理事务及接收队列。真实双机网络和 Muse 接入未验收。状态字典见 [统一管理规格](unified-state-management.md)。

## 存储与时间规则

业务事件统一保存在 `storage/state/events/<SHA256>.json`。新事件包含 UTC 微秒操作时间 operation_at、提交时间 committed_at、device_id、设备序号、request_id、对象、字段、值和上下文版本。相同对象的不同字段独立合并；相同字段按 `(operation_at, device_sequence, device_id, event_id)` 选择唯一最新操作，文件到达顺序不影响结果。

重复 request_id 不重新打时间，同一 ID 不能用于另一操作。系统时钟回拨时，新操作推进到已观察到的时间之后；两台仍应开启自动校时。文件 mtime、接收和导入时间不参与排序。已读/未读按最新操作取值，不再要求人工处理相反阅读值冲突。context_version 保留作上下文和兼容参数，不以旧页面版本拒绝一个新的明确阅读操作。

原 `storage/reading-state/events/` 只读兼容；服务启动或统一 CLI 将旧事件原样复制到新目录，不改变 SHA 或请求 ID。旧事件没有点击时间，作为历史基线，不能用导入时间覆盖新的未读操作。原 19 条已读已兼容。浏览页不再提供 localStorage 导入按钮；未迁移的旧标记仅在原浏览器本地兼容显示，服务端状态仍优先。

## 生命周期与应用确认

生命周期字段为 active / trashed / purged。新的阅读操作不会覆盖删除。删除/恢复清单保存待发布事件；提交成功而暂时无法发布时，启动和后台会补发。永久清理的待发布记录放在回收站外，清单和部分文件被移除后仍可重试。恢复保留原阅读状态。purged 对该 card_id 是终态，重新采集使用新身份，普通恢复不能伪造已清理的字节。

收到删除/清理事件后立即屏蔽该卡片。旧阅读快照保守返回 unavailable，等待重新 prepare；旧语义索引仍包含目标时拒绝检索。统一阅览服务 8763 每约 5 秒检查待应用状态，通过原事务队列执行删除、恢复和清理，继续校验 ID/SHA、共享来源、关联行、归档和完整索引。缺原文、哈希不同或无法核验时保持待应用，不覆盖本机资料。

应用远端事件不会生成新的业务操作，避免两端互相回写。各机分别写入 `storage/state/receipts/<device_id>/<event_id>.json`，只有本机事实核验成功才确认。已验证回滚完成的远端删除/恢复失败会自动退避重试；无法确认回滚的 `recovery_required` 任务不会自动重放。永久清理优先由 durable outbox 恢复，审计记录落盘后才提交生命周期事件并移除 outbox。统一网页和 API 由同一 8763 服务提供；只读 MCP 仍不会执行生产事务。

## 双机配置

| 设置 | 值 |
| --- | --- |
| 文件夹 ID | `my-ai-memory-state`，两边相同 |
| 路径 | 各自仓库的 `storage/state/` |
| 类型 | Send & Receive |
| 内容 | events 和 receipts；忽略 `*.tmp` |
| 运行 | 文件监视开启，保留周期扫描，此目录保持启用 |

配置助手默认预览，`--apply` 在 Syncthing 停止时备份配置、添加文件夹并复用现有 web 文件夹的受信任设备，保留原 posts/web 配置；不会启动服务，也不会自动接受另一台共享。

```powershell
.\.venv\Scripts\python.exe scripts/configure_state_sync.py
.\.venv\Scripts\python.exe scripts/configure_state_sync.py --apply
```

另一台升级相同代码后，接受同 ID 文件夹并选择本地 `storage/state/`。若此前配置过独立 reading-state 文件夹，确认迁移完成后暂停旧目录，只让统一目录继续写入。runtime、锁、任务队列、回收站、活动 LightRAG 数据库不参与同步。

Markdown/代码仍由 Git 传输，posts/web 仍按原方案，GitHub 源码按固定 commit 恢复。事件到达不表示正文和索引已经到位。`pending_content` 和 `pending_lifecycle` 显示尚缺条件。直传需要两台在线时间有交集；无交集时使用常在线 NAS/小主机保存文件。网络中继不能代替离线存储。

## 使用入口

```powershell
# 查看统一状态和每台设备应用确认
.\.venv\Scripts\python.exe scripts/memory.py state status
# 显式记录本机正式卡片/来源/采集元数据；不建索引、不推送 Git
.\.venv\Scripts\python.exe scripts/memory.py state publish
# 手工事件包备用；输出文件须不存在，导入只追加
.\.venv\Scripts\python.exe scripts/memory.py state export --output C:\Temp\state-A.json
.\.venv\Scripts\python.exe scripts/memory.py state import --input C:\Temp\state-B.json
```

`GET /api/v1/state`：统一 8763 服务返回卡片阅读/生命周期元数据，不暴露 Inbox 或生产队列；本机管理队列仍通过阅览页管理接口读取。两种 MCP 都提供 get_state_status；需重新连接加载新工具。

原 reading-state CLI、GET/POST /api/v1/reading-state 和 get_reading_states/set_reading_state 保留兼容，底层共用统一存储。网页每 15 秒及获得焦点时刷新；浏览器离线操作队列未实现。本机服务运行但电脑断网时可记录事件，联网后再同步。读卡片、搜索均不会自动标为已读。永久清理会追加并保留 `permanently_purged` 审计记录；生命周期事件和各设备应用回执保留，不能因清理卡片或任务文件而删除，否则离线设备可能重新显示旧状态。

## 验证与边界

测试覆盖时间顺序、同时间戳、回拨、幂等、字段隔离、旧记录、确认交换、真实临时文件事务、失败回滚、补发、部分清理，以及两个临时设备目录删除/恢复/清理收敛且不互相生成新操作。事务测试模拟索引响应；真实双机网络、完整 RAG 重建和 Muse 接入尚未验收。

共享生产权 owner/session/epoch、P2 完整 release 发布和自动覆盖内容文件尚未实现。旧永久清理记录若没有可核对的稳定 `card_id`，会保留为待核实项，不会按文件名猜测或生成墓碑事件。继续遵守单生产端及原 Git/归档校验流程；统一状态不绕过这些约束。

2026-10-30 本机验收（统一入口前的双服务版本）：65 项自动测试通过；8762/8763 均提供 schema 2 统一状态，实际页面各显示 19 条已读，筛选只有全部/未读/已读，浏览器无脚本错误。当前待应用生命周期和内容版本均为 0；647 个原文文件的路径、大小和 SHA-256 核对通过。新 Syncthing 文件夹已在本机配置并备份原配置，但未启动 Syncthing、未确认对端接受。永久清理会追加并保留审计记录，同时保留生命周期事件与设备回执；双机同步仍须在两端接受文件夹并验收。当前浏览页已统一到 8763；上述测试记录不代表本次入口调整重新运行了自动测试。
