# My AI Memory 工作约定

本仓库使用 Inbox 收集链接，Codex 调用工具下载、归档并整理 Markdown，LightRAG 负责索引、查询和图谱展示，再由 Codex 检索并回查来源。

## 当前功能边界

- 采集保存 URL、标题、来源、创建日期和可选备注/分享文本。
- 分析仅由用户请求触发；采集时不自动抓取网页、X 推文或 GitHub README，也不后台摘要、分类或生成报告。
- 处理时将收藏原文、已核实事实、分析判断和待核实内容分开记录，并保留可追溯来源。
- iOS 快捷指令目前只有配置文档；未在设备上安装或验收时，不得描述为已完成。
- 用户未明确要求时，不提交、推送或通过外部 API 写入资料。
- `memory.py reader start` 与 `reader_mcp_server.py` 只读已显式准备的本机阅读快照，不提供网页，也不自动处理 Inbox、下载来源、恢复归档或重建索引。唯一阅览网页由 `start.cmd` 启动，包含经授权的删除管理；`start.cmd stop` 用于停止服务。`reader prepare` 是显式写入本机副本的操作。例外仅为用户明确要求的已读/未读个人状态：网页与 Agent 共用服务端事件，以 card_id 关联，不修改卡片或索引，检索和打开资料不得自动标记；双机只合并追加事件，不同步锁文件，配置见 docs/reading-state-sync.md。Tailscale 远程网页访问只允许通过 Serve 到 loopback 的 HTTPS 代理，并校验本机 `storage/runtime/reader-access.json` 中的精确主机名和用户身份；不监听 `0.0.0.0`，不启用 Funnel。共享生产权和完整 release 发布仍待实现，不能据此放宽现行单机生产约定；使用范围见 docs/reader-startup.md。

- 阅览网页可按用户选中的一张卡片或多张已读卡片立即生成详细笔记，或加入下次 Inbox 处理。排队请求、待审阅草稿、已保存笔记和删除标记使用 `storage/state/notes/`，随现有统一状态文件夹同步。笔记关联来源卡片，独立于 LightRAG 和 Git。每日 Inbox 生成环节只在指定设备运行。详见 docs/reader-startup.md。

## 新会话与启动前检查

- 统一状态已使用 `storage/state/events/` 与 `storage/state/receipts/`，按对象/字段独立选择最新 UTC 操作时间；旧 reading-state 目录只读兼容。此元数据目录可作为独立 Syncthing 文件夹，不能扩展归档哈希清单到整个 storage。阅读端仅按用户操作更新阅读状态和本机个人笔记，并屏蔽已知删除；生产管理服务通过现有事务队列应用受信任的删除/恢复/清理事件，完成后分别确认。不得凭时间新跳过 ID/SHA、来源、回滚、索引或单生产端约束。入口与边界见 docs/reading-state-sync.md。

- 每次在本仓库开启新的 Codex 任务时，先从 GitHub 检查并拉取仓库更新，再检查存储同步与待恢复的 GitHub 项目归档；在这几项检查前不要开始改文件。
- 先运行 `git fetch origin` 并检查分支、工作区和 `HEAD...@{u}`。只有工作区干净、分支跟踪远端且远端仅领先时，才运行 `git pull --ff-only`。若有未提交改动、分支分叉或没有上游分支，保留现场并报告，不重置、不暂存、不覆盖，也不擅自推送。
- 拉取后只检查 Syncthing 同步范围 `storage/posts/` 和 `storage/web/`：运行 `scripts/storage_sync_index.py verify`，并检查 Syncthing 这两个文件夹及对端状态。确有待同步文件且 Syncthing 未运行或文件夹暂停时，启动 Syncthing 并恢复这两个文件夹；等待两端显示 **Up to Date** 后再次运行 `verify`。若同一路径哈希不同，先备份并人工比较，不自动覆盖或接受新哈希。无待同步差异时不要为了启动应用而启动 Syncthing。
- Git 拉取后运行 `scripts/memory.py restore-archives --dry-run`。有明确仓库与固定 commit 的待恢复项且没有阻塞时，运行 `restore-archives` 并确认 `ready: true`；阻塞项原样报告，不猜测仓库。GitHub 代码镜像不属于 Syncthing 同步范围。
- 上述检查通过后，用户需要本机服务时再运行 `start.cmd`。它负责校验本地存储清单、恢复归档和启动 LightRAG/阅览器，但本身不会拉取 GitHub，也不会启动或控制 Syncthing。

## 内容归档与 LightRAG

- Inbox 采集脚本和 iOS 分享流程保持简单；正文抓取只在用户要求整理后执行。使用当前项目目录。
- Codex 负责判断、核实、总结和调度，可调用免费开源工具：Git 保存代码，gallery-dl 读取 X，trafilatura 提取网页正文；复杂页面可由浏览器配合 SingleFile 保存后导入。工具输出仍需核对，不把下载成功等同于事实核实。
- GitHub 优先使用固定 commit 的 README 和必要文档核实项目用途、功能与限制，直接提取读者需要的信息，不另写 README 总结；来源自述与独立验证分开标注，同一归因不在多个章节重复。需要时再查实现。必须归档代码并记录 commit；`mirror.git` 大于 100 MB（100,000,000 字节）时只保留最新归档 commit 的浅快照，小于或等于该值时允许保留 Git 历史。移除历史前校验最新代码树、子模块和 LFS；未保存完整时不得宣称完整归档。
- 卡片摘要、要点和正文不能重复同一段信息；删除“README 总结”、导读、泛化价值评价和空的下一步清单。保留对判断有用的事实、来源、许可、限制与验证状态；具体写法见 `docs/content-workflow.md` 和 `templates/`。
- 执行命令以 docs/content-workflow.md 为准：先 memory.py inbox 读取所有待处理条目，再 decide、archive、整理卡片、finish。无法确认目标或下载失败的条目继续留在 Inbox。
- 实际内容在 storage/；正式 Markdown 在分类目录；LightRAG 管理可重建的向量、关系图、查询与可视化。只有 record_kind: knowledge_card、status: processed、graph_include: true 的卡片允许同步，原采集记录和源码不进入索引。
- 优先使用 my_ai_memory MCP 工具。Codex 在当前会话中理解、总结、提取关系并回答；LightRAG 不调用生成模型，Ollama 仅运行免费的 BGE-M3 嵌入。不得读取或转用 Codex 登录令牌当作通用 API Key。用户要求整理并入库时可同步到本机 LightRAG；GitHub 提交/推送仍需明确要求。
- 用 submit_curated_knowledge 预览并提交，用 knowledge_status 确认 processed。完整索引成功后才切换，失败保留上一份；接收成功不代表索引完成。关系由 Codex 写入正式卡片的 knowledge-graph 块并逐条附证据。
- 阅览页点击删除后需再点击一次确认按钮才开始处理，不要求输入标题；事务开始后进度窗口可关闭，服务端继续处理。只允许处理已入库正式知识卡片。删除操作将卡片、未被其他卡片共享的原始采集记录与来源归档一起移入 `storage/trash/`；阅览器以独立页面展示回收站，提供搜索、分页、逐条或全部永久清理。永久清理需二次点击确认。恢复时校验原路径无冲突并校验文件，移回卡片及独占来源后重建本地图谱和完整 LightRAG 索引；索引成功后才从回收站移除。任一步失败都回滚到回收站并核对图谱与索引；无法完全回滚时标记为待恢复并允许重试。共享来源会保留。永久清理时，连同含目标卡片或正文中引用目标路径的非活动 LightRAG/阅览快照一起删除；若活动 LightRAG 索引仍含该路径则停止清理，要求先重建索引。永久清理成功后追加并保留 `permanently_purged` 审计记录；清理中断时由 durable outbox 重试并补记审计。卡片生命周期事件和每台设备的应用回执长期保留，作为跨设备删除/恢复/清理状态的同步依据，不能随操作任务清理。重建本地图谱时移除该卡片专属边和不再被引用的实体，其他卡片仍引用的实体与关系保留；LightRAG 新快照确认成功后才算删除完成，失败必须恢复卡片及已移动来源并重建本地图谱。
- 每次删除前自动扫描所有可入库正式卡片中的目标相对路径。只自动移除 `Related Projects`、`Relation To My Research` 或对应“关联/相关”章节下、独立且只指向目标卡片的列表项；将原行和校验值写入删除清单，以便事务回滚或恢复卡片时精确还原。若路径出现在正文、多个卡片共用的列表项或其他无法安全拆分的位置，停止删除并报告卡片路径和行号，先人工整理；不得留下已删除卡片的精确路径引用。
- 删除关联行使其他排队卡片的 SHA256 改变时，只在删除清单中的前后 SHA256 变更链与当前文件完全吻合时刷新排队任务的校验值；其余文件变化仍拒绝处理，以免破坏多卡片队列的版本保护。
- 删除前同时扫描 `.playwright-mcp/page-*.yml` 页面快照；含目标卡片路径或标题的快照及时间相邻 10 秒内的 `.png` 截图作为事务来源移入回收站。删除失败时回滚，恢复卡片时还原；永久清理时一并删除。清理已有删除项时，也要移除匹配的旧页面快照。
- 回答研究问题时优先 search_knowledge（或 memory.py query），由 Codex 提供主题与实体关键词，只取检索数据；最终回答由 Codex 根据 references 回查本地正式卡片和归档后生成；同时搜索未入库 Inbox。LightRAG 不可用时说明未查询服务，降级本地检索。推论和待核实信息仍要明确标注。

## 处理 Inbox

- 对话中“更新 Inbox”或“处理 Inbox”默认指先检查远端仓库的 Inbox，再把新增记录更新到本地、逐条整理归档并提交索引；不能只看本地目录或 MCP 待处理列表。
- 每次先 `git fetch origin`，用 `git ls-remote --symref origin HEAD` 确认远端默认分支，统计该分支 `inbox/` 下所有 `status: inbox` Markdown 并阅读全文。与本地待处理及已归档记录按路径、采集 ID 和来源去重；明确报告远端待处理总数、已处理数和阻塞数。
- 若工作区干净、当前分支跟踪远端且只落后，可按启动检查执行 `git pull --ff-only`。若工作区有改动、没有上游或发生分叉，不拉取或覆盖；只将远端新增且本地不存在的 Inbox 记录增量复制到 `inbox/`。同一路径内容不同则保留现场并报告，不猜测或覆盖。
- 新采集记录以 `.md` 文件直接放在 `inbox/` 根层；文件名不得含 `/`，不要按年、月或日期建立子目录。
- 用户要求处理 Inbox 时，先清点并阅读所有 `inbox/` 下 `status: inbox` 的 Markdown 文件，再逐条分析。
- 每次处理 Inbox，在阅览快照检查后运行 `.\.venv\Scripts\python.exe scripts/memory.py notes process` 处理本机笔记队列。当天没有新增 Inbox 也执行。草稿在「我的笔记」等待审阅，失败项保留到下轮，结果随 Inbox 分开报告。
- 只在实际处理期间将状态改为 `analyzing`；完成整理后改为 `processed`。低价值内容经用户要求或认可后改为 `archived`。
- 逐条打开原始链接；需要核实外部信息时优先查阅项目、论文或文章的一手来源。清楚区分收藏原文、已核实事实和分析判断；无法核实的字段标为“待核实”，不得根据链接标题臆测内容。
- X 收藏先读取正文并判断内容主体。介绍 GitHub 项目的，应沿推文中的链接或明确项目线索找到并核实对应仓库，以仓库代码和相关文档为实际内容保存目标，使用项目模板整理；保留推文 URL 作为发现来源，不另建只有导流内容的推文知识卡片，也不要求新增推文全文归档。已经保存的分享文本和用户备注仍需保留。
- 普通 X 图文以推文本身为内容主体，保存正文和附件后使用 X 模板整理。兼有项目介绍与独立观点/教程的内容同时保留必要的原创信息，并与项目卡片关联。无法读取且没有明确仓库线索、存在多个无法判定的候选仓库时，保留在 Inbox 待核实，不猜测目标仓库。
- 以最终内容主体选择知识卡片模板和分类，原 Inbox 记录的 `type` 仍表示最初采集来源。通过 X 发现的项目卡片同时注明推文 URL、核实后的仓库 URL、代码归档位置和 commit；同一仓库的多条推荐优先关联到同一项目卡片及代码归档。
- 有价值的内容按类型在 `robotics/`、`llm/`、`papers/` 或 `tools/` 创建知识卡片；GitHub 项目使用 `templates/project.md`，X 内容使用 `templates/x-post.md`，论文或一般网页使用 `templates/research-note.md`。
- 每张卡片保留原始来源 URL 和 Inbox 记录路径；已核实事实尽量附直接证据链接，分析判断明确标为判断或推论。
- 如果原始页面无法访问且 Inbox 记录没有足够正文，不要编造摘要或观点；将该条恢复为 `inbox` 并在最终结果中说明阻塞原因。
- 卡片完成后，将原 Inbox 记录移动到目标分类目录并更新状态；保留原始 URL 和备注。低价值内容保留在 Inbox 并标记为 `archived`，不要删除收藏。
- 全部可处理记录完成后预览并提交完整知识索引，轮询至 `knowledge_status` 为 `processed`。索引与阅览网页快照彼此独立；若用户要在阅览网页看到新卡片，索引成功后再运行 `scripts/memory.py reader prepare`。
- 只有用户要求时才在 `reports/` 创建日报或跨项目比较报告。

## 分类

- 机器人、VLA、ROS、Isaac、机器人强化学习和控制：`robotics/`
- LLM、Agent、Transformer、RAG 和 MCP：`llm/`
- 论文、预印本和研究文章：`papers/`
- 通用软件、库和开发工具：`tools/`
- 在不改变主目录的前提下，可在知识卡片 front matter 中用可选 `subcategory` 细分主题；例如 `tools/` 当前细分为 AI 视频与动画制作、视觉设计与图片生成、AI 游戏与互动创作、内容运营与创作者工具、产品使用与订阅经验、开发与设计参考、金融信息与市场工具。
- 跨类别内容放到最贴近其主要贡献的目录，并在卡片中注明关联类别。

## 文件与回答

- Inbox Front Matter 使用 `type`、`status`、`created`；类型为 `github`、`x` 或 `web`。
- 使用 `templates/inbox.md` 作为采集格式起点。
- 标题与文件名保持简洁可读，知识卡片文件名使用小写 kebab-case。
- 查询时同时检查 Inbox 和分类目录，指出结论对应的文件与 URL，并标明不确定之处。
- iOS 设置细节以 [docs/ios-shortcut-setup.md](docs/ios-shortcut-setup.md) 为准；整理细节以 [docs/content-workflow.md](docs/content-workflow.md) 为准。
