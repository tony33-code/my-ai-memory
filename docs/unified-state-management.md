# 双机状态清点与统一管理规格

日期：2026-10-29。依据当前重构分支实际代码核对。

本文件统一后续状态命名、归属、时间戳与合并规则。2026-10-30 已实现统一事件、阅读适配、生命周期事务补发、接收队列及统一 CLI/HTTP/MCP 查询，保留原 19 条已读。真实双机网络、共享生产权和完整 release 发布仍未验收或实现；使用方式见 [统一状态同步](reading-state-sync.md)。

## 1. 代码中实际存在的状态

| 维度 | 当前状态/字段 | 当前保存位置与入口 | 双机管理方式 |
| --- | --- | --- | --- |
| Inbox 工作流 | inbox、analyzing、processed、archived | Inbox/采集记录 front matter；memory.py、mcp_server.py | 同步业务结果；各机处理中的任务进度另存 |
| 分流决定 | project、post、mixed、web、unresolved，decided、source_sha256 | common.job_path 对应 decision.json；memory.py decide | 与采集对象、原始 SHA 和归档任务关联，不单独同步运行目录 |
| 正式卡片身份与内容 | card_id、path、SHA256、分类、subcategory、标题、正文、来源/仓库、证据和关系 | 分类目录 Markdown；memory.py finish、graph.cards | 新增/修改/移动是内容版本变更；同步目标版本后校验实际文件 |
| 入库策略 | record_kind、status=processed、graph_include | 卡片 front matter；graph.cards、curated_documents | 区分“允许入库”和“本机索引已完成” |
| 阅读状态 | 已读/未读、version、heads，当前还存在后台冲突/半同步检测 | reading_state.py；storage/reading-state/events；网页/两种 MCP | 个人共享字段，后续按操作时间戳取最新 |
| 卡片生命周期 | 正常、移入回收站、恢复、永久清理 | viewer_server.py；trash 清单和 deletion-log.jsonl | 统一成 active / trashed / purged；恢复是 trashed→active 的显式操作 |
| 回收站事务 | pending、completed、restoring、restored、rolled_back、recovery_required；deleted_at、completed_at、restored_at | storage/trash 内 manifest；run_delete / run_restore | 同步生命周期结果与操作关联；各机回收站文件、事务进度仍各自管理 |
| 永久清理 | 终态 purged；历史阅读/索引快照清理 | viewer_server.py run_purge、统一状态事件、deletion-log.jsonl | 成功后追加并保留永久清理审计行；生命周期事件和各设备回执保留用于状态收敛；失败/中断事务由 outbox 重试，并补记审计 |
| 来源归档 | complete、kind、commit、content/mirror、SHA、local_content_retained | archive.py；各来源 manifest | 记录选定来源版本；是否已下载、字节是否完整必须由每台验证 |
| Git 归档保留 | history_archived、history_downloaded、history_removed_at、保留 commit | archive.py；GitHub 归档 manifest | 保留策略一致，各机实际保留范围如实记录；保留 100,000,000 字节原规则 |
| 本机操作队列 | queued、moving、indexing、restoring、purging、rolling_back、completed、failed、recovery_required | viewer_server.py；storage/delete-jobs；进程内队列 | 本机执行状态，不覆盖另一台队列；可以只读上报 |
| LightRAG 索引 | idle、queued、processing、processed、failed、interrupted；revision、generation、active/job | deploy/lightrag/codex_server.py；graph.index_status | 每台独立构建、验证和激活，不复制活动数据库 |
| 阅读快照 | snapshot_id、manifest_sha256、ready/unavailable；活动指针 | reader.py；storage/read-releases | 目标发布版本可共享；本机是否装配完成、当前活动版本独立确认 |
| 设备同步/校验 | posts/web 文件清单、哈希、缺文件、Syncthing 对端/文件夹状态 | storage_sync_index.py、storage-sync-index.json、Syncthing | 字节同步结果与应用就绪结果分开；不得用一台的通过代替另一台 |
| 本机生产互斥 | .memory.lock、阅览管理事务锁、任务串行队列 | common.mutation、viewer_server.py | 锁/PID 不同步；跨机生产权仍需独立协调协议 |
| 页面临时状态 | 搜索词、分类筛选、当前卡片、图模式、返回栈、滚动/缩放、删除后视图恢复、通知 | viewer.html；内存、sessionStorage | 本机临时体验，不纳入跨机业务同步 |
| 服务与配置 | LightRAG/Ollama/阅览器健康状态、模型可用性、路径、端口、密钥 | start.ps1、本地 .env、服务运行状态 | 各设备本地维护；健康状态可上报，密钥和本地配置不随事件同步 |

尚未实现但原方案必须覆盖的状态：跨机生产权 owner/session/epoch、目标 release、各设备 active release/index revision、删除/清理 applied 确认、离线设备待确认、设备注销。它们不能因代码里暂时没有就遗漏。

目前没有独立的星标、置顶、评分、稍后读、跨设备阅读进度功能。本轮不新增这些产品功能。卡片标签、摘要和证据属性属于内容版本，不再建立另一套个人状态。

## 2. 统一管理边界

统一一个状态业务层和查询入口，内部区分三类记录：

1. **共享业务状态**：阅读、生命周期、采集结果、内容版本/路径/分类、入库策略、来源选定版本、已发布版本。
2. **设备执行与观测状态**：任务进度、文件完整性、归档保留实况、本机索引、阅读副本就绪、同步确认。以 device_id 分区，可以汇总展示，不能互相覆盖。
3. **协调状态**：生产权、设备登记、注销和发布授权。继续使用原设计的条件更新/epoch；时间戳用于审计，不能凭较晚的本机时钟抢占生产权。

网页、MCP、CLI 只调用统一业务层。reading_state.py 后续作为兼容适配，不再自己定义一套排序、导入和同步规则。删除/恢复/清理仍调用现有事务执行器，由执行器发布成功记录；不能提供一个通用写接口就允许消费端绕过事务修改生命周期。

页面不新增“状态冲突”筛选项。可自动按最新时间选择的字段自动合并；缺来源、哈希校验失败、权限/事务未完成属于执行问题，显示对应待完成原因，不伪造业务成功。

## 3. 共享业务状态字典

| 对象 | 字段/维度 | 值与身份规则 | 更新者 |
| --- | --- | --- | --- |
| card | reading | read / unread；card_id 不随路径变化 | 用户明确操作的网页/Agent |
| card | lifecycle | active / trashed / purged | 已成功提交的删除/恢复/清理事务 |
| capture | workflow | inbox / analyzing / processed / archived | 正式采集/整理流程；补稳定 capture_id |
| capture | routing | 已核实的分流种类、目标仓库、原始记录 SHA | Codex 调度的分流步骤 |
| card | content_revision | 指向 path、SHA、来源映射和分类等完整内容版本 | 持有生产权的发布流程 |
| card | index_policy | include / exclude；仍满足正式知识卡片准入规则 | 生产流程 |
| source | selected_revision | 固定 commit/内容 SHA/manifest SHA | 已校验归档的生产流程 |
| library | published_release | 完整 manifest 的 release_id、SHA、对应 Git commit | 已完成并获授权的发布流程 |

`archived` 指 Inbox 的低价值留存，不等于回收站删除。`processed` 指卡片已完成整理，不等于任意电脑 LightRAG 已处理完。`restore` 是操作，恢复后的生命周期值是 active，避免 active/restored 两个值表达同一状态。

同一卡片这些字段分开合并。例如 B 在较晚时刻标记已读，只能更新 reading，不能覆盖 A 已设置的 trashed。有效生命周期不是 active 时，对外隐藏正文/来源；恢复成功后保留之前的 reading，不自动标记未读。

## 4. 统一事件格式与时间戳

新事件包含 schema_version、request_id、device_id、device_sequence、object_type、object_id、field、value、operation_at、committed_at、context_version；事件 SHA 是 event_id 和文件名，生命周期通过 value.delete_id 与原事务清单绑定。

- operation_at 由操作发起设备的服务端首次接收用户操作时生成，UTC、固定微秒精度；这是“以最新为准”的比较时间。
- committed_at 表示该操作成功落地的时间，用于执行审计；重试或传输不得更改 operation_at。
- 来源设备生成事件后保持不可变；另一台接收时只增加自己的 received/applied 记录。复制文件的 mtime、接收时间、导入时间不参与业务新旧比较。
- 同机生成的时间应保持递增；系统时间回拨时不能让下一次明确操作排在该机旧操作之前。设备应开启系统自动校时，两个严重失准的设备无法只靠墙上时间保证真实先后。
- 相同对象、相同字段的有效事件按 `(operation_at, device_sequence, device_id, event_id)` 确定唯一最新值。相同微秒的操作仍有确定结果，不能取决于先收到哪个文件。
- 以 request_id 幂等去重；网络超时重试返回原事件，不给旧操作重新打一个更晚时间。
- request_id/事件内容重复但不一致时拒绝；文件 SHA 错误、未知 schema 不参与选新，保留待检查记录。
- 旧 19 条已读没有原始点击时间，兼容为“旧版本基线”，优先级低于带有效时间戳的新操作。保留原事件与恢复备份，不能编造原始操作时间，也不能将重复导入当作一次新已读操作。
- 已有旧事务用其可核实时间作迁移依据；没有可靠时间的项标记 legacy，不能用新迁移时间反压已有新事件。

“最新”只决定目标业务状态。没有前置文件、校验或授权的操作不是可激活的成功状态，不能凭时间新就把未完成事务标记完成。

## 5. 删除、恢复、永久清理的统一处理

顺序为：接收操作并分配时间/幂等 ID → 本机事务准备 → 文件/来源/引用处理 → 图谱和完整 LightRAG 索引确认 → 提交成功事件 → 发布到其他设备 → 各机执行并确认。

失败保留前一个有效业务状态并记录本机失败/回滚结果。需要防止“卡片已删除，但共享事件漏发”：提交记录必须包含可重试的发布 outbox，启动/导出时可补发；不能依赖一次不可靠的内存回调。

| 情况 | 统一规则 |
| --- | --- |
| 先收到较新的删除，再收到较老的正常/恢复记录 | 保持较新删除，不因旧文件到达而复活 |
| 较新的显式恢复 | 引用原删除 event_id/事务和期望内容 SHA；文件完整、路径无冲突、索引成功后才激活 active |
| 已知删除事件到了，正文处理尚未完成 | 先屏蔽访问，记录该设备待应用；不宣称物理删除完成 |
| 恢复事件到了，原文/归档没到 | 目标为 active，本机 applied 仍为待恢复，继续屏蔽缺失内容；不下载新网页冒充原版本 |
| 较新的阅读操作到了 | 仅修改 reading，不改变 lifecycle |
| 文件存在但没有合法恢复记录 | 不视为恢复，不让旧分支/旧离线副本绕过删除 |
| 已永久清理后收到普通恢复 | 不能凭较新时间恢复不存在的字节；拒绝普通恢复，重新采集按新对象处理，或由单独明确授权的备份恢复流程处理 |
| 另一台离线 | 本机成功、对端待确认；不能显示两台全部完成 |

删除/恢复/清理的二次确认、事务回滚、共享来源保留、关联行校验、页面快照清理、100 MB Git 镜像规则、完整索引切换等原约束全部保留。时间戳不改变这些执行条件。

## 6. 设备本地状态和统一查询

统一查询应组合以下视图，但不能混成一个 status 字段：

- `business`：共享业务状态，各字段的值、operation_at、事件来源设备。
- `desired`：最新业务操作要求本机达到的目标版本/生命周期。
- `devices[device_id].applied`：实际已应用的事件与版本，包括 applied_at。
- `devices[device_id].files`：缺失、哈希校验、归档与来源就绪。
- `devices[device_id].index`：目标 revision、本机 active revision、处理进度和失败。
- `devices[device_id].reader`：本机 active snapshot/release、就绪情况。
- `devices[device_id].jobs`：本机排队、处理中、失败、回滚、待恢复。
- `coordination`：生产权 owner/session/epoch 及登记设备，受条件更新约束。

设备确认的主键是 `(device_id, event_id)`，B 的成功不能覆盖 A 的待处理。每台对某个事件成功 applied 后，不能因晚到的旧 queued/processing 报告把结果回退。`last_seen_at` 只代表最近收到该设备消息，不表示其在线或内容已一致；在线状态应带观测时间，不把过期报告当实时信息。

页面临时筛选、滚动、缩放、返回栈和浏览器通知继续本地保存；不为它们新增分布式状态。未实现的星标、置顶等功能不提前扩展。

## 7. 存储与同步收口

目标结构：

```text
storage/state/events/           共享业务不可变事件
storage/state/receipts/         按设备区分的应用确认（只含元数据）
storage/runtime/state/          本机设备身份、时钟/序号、锁、缓存、outbox 执行进度
```

完成迁移后，原 reading-state 事件目录只读保留为兼容来源，不再并行维护两个可写权威；合并接口需按事件/请求 ID 去重。统一状态文件夹 ID 为 `my-ai-memory-state`，与此前仅阅读状态的配置方案合并，避免现在先配一个目录、删除/恢复再配一个目录。配置助手提供停止状态下的备份和添加；对端仍需接受，配置文件存在不代表双机同步完成。

Syncthing 只传共享事件与应用确认；不传整个 runtime、队列、数据库和回收站。Git 继续传正式卡片/程序/发布清单，posts/web 继续原方案，GitHub 代码按固定 commit 恢复。事件、清单、字节可能乱序到达，由统一状态服务维护待应用条件。

双机在线有交集时可直传；无交集时需要常在线第三节点保存状态文件。网页/MCP 共用业务层；远程身份认证、生产权和资料发布的尚未实现部分仍按原重构阶段完成。

## 8. 接入顺序与验收

1. 先实现统一事件校验、设备身份/序号、时间排序、幂等与可重建投影；兼容旧 19 条已读，备份先行。
2. 阅读状态接入统一服务；两端离线相反修改按最新时间收敛，同时间戳也一致，不再要求用户处理阅读值冲突。
3. 删除/恢复/清理接入持久 outbox 与生命周期；先做真实事务成功/失败/重启补发测试，再做接收端屏蔽和本机应用。
4. 接入采集结果、内容版本、路径移动、入库策略、来源版本和发布指针；不增加一个能绕过生产权的通用状态写 API。
5. 汇总各设备本地执行和 applied 确认；接入协调协议后验证生产端切换。

必须覆盖：不同字段互不覆盖、乱序/重复传输、同时间戳、系统时间回拨、失败/重试不抬高旧操作时间、删除后旧文件回流、恢复时缺来源、清理后旧恢复、部分清理失败、共享来源、某台离线、设备确认不回退、旧记录重复导入，以及浏览器和 Agent 一致。

完成状态需要分别报告“定义已统一”“本机已接入”“两机已传输”“两机实际应用成功”。不得把第一项当作后面三项。
