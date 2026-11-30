# 内容整理、归档与 LightRAG 使用

## 各环节负责什么

**Inbox 收链接 → Codex 通过 MCP 读取、下载、归档、整理 Markdown 和实体关系 → 免费本地嵌入 → LightRAG 存储与检索 → Codex 回查证据并回答。**

- Inbox：手机分享流程和 capture.py 负责平铺保存 `inbox/*.md`。
- Codex：按用户请求执行，判断实际收藏主体、选择下载工具、核实来源、整理正式文档。GitHub 以固定 commit 的 README 为起点核实事实，必要时再查实现；卡片直接写有用信息，不另做 README 总结。
- 下载工具：Git 保存仓库与 LFS；gallery-dl 读取 X；trafilatura 提取网页正文。SingleFile 可辅助保存复杂或登录后的网页，导出的 HTML 可直接导入。工具均有免费开源实现，使用仍受原站访问条件影响。
- Markdown/Git：保存正式知识和来源记录。源码、正文和附件放在当前项目的 `storage/`，不会因为建图而删除。GitHub 提交和推送按用户明确要求执行。
- LightRAG：接收审阅后的 Markdown 和 Codex 提取的关系，负责索引、检索和图谱展示；不扫描 Inbox、不直接索引代码、不调用生成模型。Ollama 仅运行免费的 BGE-M3 嵌入模型。

## 1. 安装本地整理工具

首次启动或克隆新环境时，运行 `start.cmd` 自动准备 Python 3.12 和锁定依赖；GitHub 归档按固定 commit 浅获取，Docker 镜像与嵌入模型按需下载。Windows 需预先安装 Git for Windows（含 Git LFS）和 Docker Desktop。也可单独运行安装脚本：

多机启动还会校验本机原文 SHA-256 清单，恢复旧格式项目归档，并等待本机当前正式卡片对应的 LightRAG 索引完成。完整输出保存在 `storage/startup-logs/`，排错和多机边界见 [同步说明](tailscale-storage-sync.md)。

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/setup.ps1
.\.venv\Scripts\python.exe scripts/memory.py --help
```

新环境启动时会读取正式知识卡片中的 `archive_manifests`，按仓库 URL 和固定 commit 直接以 `depth=1` 获取 GitHub 代码树，不下载完整历史；固定 SHA 用于保证归档与卡片证据一致。LFS 对象和子模块仍需递归下载并逐项校验。正常归档时，大于 100 MB 的 Git 镜像仍遵守只保留该归档 commit 浅快照的规则。X 帖子和网页归档不能从 GitHub 仓库代码推导；若这些文件缺失，应从原 `storage/` 备份恢复。可用下面的命令先查看 GitHub 归档恢复计划和其余阻塞项：

```powershell
.\.venv\Scripts\python.exe scripts/memory.py restore-archives --dry-run
```

以下命令均在项目根目录执行。下载的仓库只做归档和阅读，不执行其中代码。

## 2. 由 Codex 阅读和分流

你可以直接说：“整理 Inbox，下载实际内容，按固定版本文档核实并提取要点后归档入库。”后面的命令由 Codex 执行，不要求你手工逐条操作。

### 先清点远端 Inbox

“更新 Inbox”或“处理 Inbox”默认以远端仓库为起点。先运行 `git fetch origin`，查看远端默认分支：

```powershell
git ls-remote --symref origin HEAD
```

以下用 `origin/main` 举例；按上一步返回的实际分支替换 `main`。从远端树列出记录，并精确统计待处理项：

```powershell
git ls-tree -r --name-only origin/main -- inbox/
git grep -n -E '^status:[[:space:]]*inbox[[:space:]]*$' origin/main -- inbox/
```

先阅读所有远端待处理记录，再与本地 Inbox、四个分类目录中的采集记录/正式卡片及代码归档清单按路径、采集 ID、规范化来源 URL、仓库和固定 commit 去重，并报告远端总数、本地待处理数、已处理数和阻塞数。本地目录为空或 `list_inbox` 返回空都不能代替远端清点。完成这份去重表前，不访问外部来源、不复制远端记录、不下载或归档代码。已处理的完全重复来源直接计为已处理；同一仓库和 commit 的新发现来源复用现有完整归档与卡片，只补充来源和保留采集记录，不重新下载代码。

只有工作区干净、当前分支跟踪远端且远端仅领先时才按仓库启动约定 `git pull --ff-only`。若工作区有改动、没有上游或发生分叉，不拉取整个分支；先保留现场，把远端新增且本地不存在的 Inbox 文件增量复制到 `inbox/`，再由 MCP/CLI 处理。复制前检查目标路径不存在；相同路径内容不一致时停止该条并报告，不覆盖。处理结果只在本地归档和索引；GitHub 提交、推送仍需明确授权。

先读取所有待处理记录：

```powershell
.\.venv\Scripts\python.exe scripts/memory.py inbox
```

Codex 打开来源，决定该条属于以下哪一种，再记录阅读依据：

- `project`：GitHub 链接或主要介绍 GitHub 项目的 X。核实仓库，保存代码和文档；保留 X 发现链接，不额外创建导流推文卡。
- `post`：普通 X 图文。保存实际正文、作者、发布时间、附件后整理。
- `mixed`：项目加独立观点/教程。保存仓库和有价值的推文原文，可在同一正式卡片中分节。
- `web`：网页、文章。保存 HTML 和正文；本版不会自动下载网页引用的外部图片、视频或动态资源。
- `unresolved`：无法读取或仓库不明确。记录原因，保留 Inbox，不猜测。

例：

```powershell
.\.venv\Scripts\python.exe scripts/memory.py decide --item inbox/example.md --kind project --repository https://github.com/OWNER/REPO --evidence "已读取原帖；正文明确介绍该仓库，已核对仓库 README 与项目名称"
.\.venv\Scripts\python.exe scripts/memory.py archive --item inbox/example.md
```

这里的路径和仓库是示例，执行时替换为实际条目。`decide` 记录 Codex 的判断，不使用标题关键词自动判断。采集记录修改后需要重新分流。

## 3. 下载实际内容

### GitHub：保存固定版本，提取有用事实

`archive` 用 Git 镜像保存代码，并固定 commit、抽出各级 README 供阅读。归档后按 `mirror.git` 实际占用判断体积：不超过 100 MB（100,000,000 字节）时保留完整 Git 历史；超过该值时先校验最新 commit 的 Git 树、LFS 对象和子模块归档，再将镜像替换成只含该 commit 的浅快照。历史版本 manifest 保留作记录，并标明本地代码已移除及当前保留的 commit。快照本身仍可能超过 100 MB；此规则只裁掉历史，不改动最新代码树。镜像形式避免在 Windows 检出不兼容的文件名。GitHub HTTPS 子模块按固定 commit 独立递归归档，其他主机或无法读取的子模块报告不完整。子模块或 LFS 未保存成功时禁止完成条目，不会把 gitlink/指针当作完整代码。GitHub 的 `clone`、`fetch` 或 `ls-remote` 遇到 `SSL_ERROR_SYSCALL` 时，归档器只对该失败命令尝试一次命令级 SSH URL 重写；不改全局 Git 设置或 origin URL。回退后仍须按固定 commit 核验 Git 树、LFS、子模块和 manifest。LFS HTTP 下载失败不能用此 SSH 回退代替，须保持阻塞；无法确认完整性时只阻塞该条，继续处理其他独立条目。

已有卡片可单独归档其仓库：

```powershell
.\.venv\Scripts\python.exe scripts/memory.py archive-repo https://github.com/handsomestWei/patent-disclosure-skill
```

命令返回 commit、README 路径、固定版本证据 URL 和 manifest。Codex 以根 README 和必要的项目文档核实用途、功能、安装条件及限制，把对读者有用的事实直接写进卡片；不另写 README 摘要，也不填“README 未说明”等空项。来源自述与独立验证要区分，归因在相关事实处说明一次即可。代码保存完整并不等于代码经过运行验证。仓库外的 Release 安装包、Issues、Wiki 不包含在 Git 镜像范围内。

目录：`storage/repositories/owner/repo/mirror.git`、`versions/commit/manifest.json`。100 MB 以下的仓库可在同一镜像中保留多个固定版本；超过门槛时只保留最新归档 commit 的代码对象，旧 manifest 仍记录原 SHA 与移除状态。

检查并按当前策略迁移已归档仓库：

```powershell
.\.venv\Scripts\python.exe scripts/memory.py compact-repos --threshold-mb 100
```

只有明确需要清理先前转成 ZIP 快照后留下的旧镜像时，才加 `--remove-stale-snapshot-mirrors`；脚本会先校验 ZIP SHA256 和解压目录。

### X：先读再判断是否需要保存原帖

```powershell
.\.venv\Scripts\python.exe scripts/memory.py read-x https://x.com/USER/status/POST_ID --output storage/imports/post.json
```

需要登录时附加 `--cookies C:\本机私密目录\cookies.txt`，使用 Netscape 格式 Cookie 文件。不要把 Cookie 放进 Inbox、卡片或提交到 Git。读取失败可改用浏览器；不可访问就留待处理。

Codex 核对输出属于原帖而非回复，检查作者、发布时间、正文和附件是否齐全。若需保存上下文，将实际读到的上下文写入导入 JSON 的 `context` 字段。长线程应分条读取和归档，不能声称只读首帖已保存整个线程。

若是普通图文或混合内容，使用 `templates/post-import.json` 的格式保存原文；`media` 可填实际媒体 URL 或相对 JSON 所在位置的文件路径，每项提供 `.jpg`、`.mp4` 等 `extension`。没有附件则 `media: []`。核对后设置 `media_complete: true`，再执行：

```powershell
.\.venv\Scripts\python.exe scripts/memory.py decide --item inbox/example.md --kind post --evidence "已核对原帖正文、作者、时间及全部附件"
.\.venv\Scripts\python.exe scripts/memory.py archive --item inbox/example.md --post-json storage/imports/post.json
```

导入的原始 JSON、正文和媒体保存在 `storage/posts/`，媒体记录 SHA256。任何附件下载失败均标记不完整，禁止完成条目。特殊流媒体下载可另用免费工具保存为本地文件后导入。

### 网页：提取正文，复杂页面可导入浏览器保存的 HTML

```powershell
.\.venv\Scripts\python.exe scripts/memory.py decide --item inbox/article.md --kind web --evidence "已阅读文章，核对来源和正文"
.\.venv\Scripts\python.exe scripts/memory.py archive --item inbox/article.md
```

如果正文为空或网站需要浏览器，使用 SingleFile 保存实际页面，再执行 `archive --item inbox/article.md --html-file C:\保存位置\article.html`。HTML 和提取的正文保存在 `storage/web/`。PDF、外部视频等需另用合适工具下载并记录，不能把正文 HTML 当作附件已保存。

### 多设备同步 `storage/posts/` 和 `storage/web/`

这两个目录不由 Git 跟踪。多设备同步前先让两台设备拉取同一 GitHub 提交并运行 `scripts/storage_sync_index.py verify`；按 [Tailscale + Syncthing 同步说明](tailscale-storage-sync.md)检查差异、临时恢复 Syncthing 文件夹，并在同步完成后两端再次验证。索引只显式接受内容变化或删除，不把单机缺失自动当作删除。

## 4. 整理正式 Markdown，再完成 Inbox 条目

### 记录与分类约定

- 采集记录使用 `type`、`status`、`created`，类型为 `github`、`x` 或 `web`；`type` 保留最初发现来源，通过 X 找到的项目仍保留原记录的 `type: x`。
- 状态为 `inbox`（待处理）、`analyzing`（处理中）、`processed`（整理完成）、`archived`（保留但暂不研究）。只有用户认可后才将低价值条目标为 `archived`，不删除原始收藏。
- 用户指定条目或范围时只处理指定范围；要求整理整个 Inbox 时先清点并阅读全部待处理记录。结果说明完成条目、仍待处理条目及阻塞原因，不自动生成日报。
- 分类：机器人/VLA/控制放 `robotics/`；LLM/Agent/RAG/MCP 放 `llm/`；论文/研究文章放 `papers/`；软件/库/开发工具放 `tools/`。跨类别内容按主要贡献归类并注明关联类别。需要更细的浏览分类时，在知识卡片 front matter 使用可选 `subcategory`，不为每个细分主题新建目录；`tools/` 当前包括 AI 视频与动画制作、视觉设计与图片生成、AI 游戏与互动创作、内容运营与创作者工具、产品使用与订阅经验、开发与设计参考、金融信息与市场工具。

按内容主体选择 `templates/project.md`、`x-post.md` 或 `research-note.md`。Codex 写入对应分类目录；原始记录与正式卡片各有用途，只有正式卡片进入 LightRAG。

每张卡保留原始发现 URL、核实后的主体 URL、原始采集记录路径和能支撑结论的证据。来源说明、核实事实、分析或待核实项按实际内容记录；没有信息的章节删掉。归档 commit 和 manifest 放在 Source/front matter。相同仓库更新同一张卡并追加发现来源，不重复建项目卡。

知识卡片 Front Matter 还应填写 `summary` 和 `key_points`：摘要用一句话说明内容主体、主要价值或关键限制；要点列出 2–4 条与摘要不同、读者判断是否使用或继续研究时最需要的信息。不要把 commit、manifest、检查日期等归档流水账放进要点。它们用于卡片总览与详情首屏，不替代正文、来源链接或证据。

### 卡片写法

- 先写读者需要知道的内容。删掉“README 总结”“本文将介绍”“本卡片整理了”“值得关注”等导读和评价套话。
- `summary` 用一句话交代主题、用处或关键限制；`key_points` 补充 2–4 条不同的信息。正文不要再抄一遍摘要或要点。
- 正文按需保留“内容、核实、限制、判断、关联”等部分，不要求每张卡片套全套标题。没有信息的章节直接删掉。
- 一个事实只写一次。合并重复的 Overview、README 介绍、研究价值、下一步等章节；不要把分类、commit、manifest、归档大小写成正文重点。
- 来源自述与独立核实分开。项目功能、性能、兼容性和结果要有来源链接；归因说明一次即可。未测试的状态集中写在限制中。
- 删除空话和重复内容时保留数据、条件、否定、时间、许可边界和不确定程度；不补造信息，不按“AI 常用词”机械替换。
- 可参考 [Humanizer-zh](https://github.com/op7418/Humanizer-zh) 的保留原意与作者声音的编辑做法。目标是准确、自然、好读，不是规避 AI 检测。

模板初始 `status: analyzing`、`graph_include: false`。完成实际内容核对和卡片审阅后：

```powershell
.\.venv\Scripts\python.exe scripts/memory.py finish --item inbox/example.md --card tools/example.md --reviewed
```

命令检查归档完整性和来源，设置 `record_kind: knowledge_card`、稳定 `card_id`、`status: processed`、`graph_include: true`，将原采集记录移动到同一分类目录。原始 URL、正文、备注保留。失败不移走 Inbox。`--reviewed` 表示 Codex 已实际核对内容，脚本本身不能判断总结是否准确。

已有卡片也须完成实际内容归档与审阅，并补齐上述字段及 `archive_manifests` 才能入库。

## 5. 本机启动与 MCP

- 双击根目录 `start.cmd`：启动 Docker、检查并下载嵌入模型、启动 LightRAG 和统一知识阅览服务，并打开 `http://127.0.0.1:8763`。首次下载可能耗时较长。
- 如页面要求 API Key，启动入口已将本机密钥复制到剪贴板，粘贴即可。密钥只存在未提交的 `deploy/lightrag/.env`。
- 运行 `start.cmd stop` 停止服务，数据保留。模型和资料都在当前项目 `storage/`。
- 知识阅览页的“返回上一级”恢复此前的视图和筛选。点击“删除”后需再点一次“确认并排队”，请求进入服务端持久化队列；可以连续提交多张卡片，服务端依次执行完整删除事务。队列进度可查看，关闭进度窗口不影响后台处理；服务重启后尚未开始的任务会重新入队，中断中的事务标记为待恢复，不会自动重放。仅限 `record_kind: knowledge_card`、`status: processed`、`graph_include: true` 的正式卡片。卡片、未被其他卡片共享的原始采集记录及来源归档会一并移入 `storage/trash/`；阅览页的“回收站”可查看条目，并逐条恢复或永久清理，支持搜索和分页。恢复前核对目标路径与文件校验值，不覆盖已存在内容；恢复时将卡片和独占来源移回原位，重建本地图谱并同步完整 LightRAG 卡片集，索引完成后才从回收站移出。任何一步失败都回滚并核对图谱与索引；无法回滚时保留待恢复状态，允许重试。共享来源保留。删除期间更新本地图谱，只有 LightRAG 新索引成功后才算完成；失败需恢复卡片和已移动来源。永久清理时同时删除含目标卡片的非活动 LightRAG 快照，保留当前活动索引及其他快照，并保留不含正文的删除审计记录。
- “清空回收站”优先于尚未开始的写入队列任务；当前正在运行的事务完成后立即清空，不必等待后续排队删除。清空开始时重新收集可清理条目，因此也会包含当前事务刚完成移入回收站的卡片。
- 删除事务持有项目写入锁，校验页面版本与本地文件一致后，先重建本地图谱，再按完整卡片语料重建 LightRAG 快照。某卡片的边会移除；只有它引用的实体会消失，其他卡片继续引用的共享实体及其证据保留。LightRAG 新快照成功并确认卡片清单一致后才报告删除完成；失败则恢复原卡片并重建本地图谱，上一份可用索引由适配层保留。
- MCP 已通过 `codex mcp add` 注册为 `my_ai_memory`。重新打开 Codex 聊天以加载工具；换目录或重建环境后，可执行 `scripts/register-mcp.ps1` 重新注册。
- 嵌入模型为 BGE-M3，1024 维；`start.cmd` 会在模型缺失时自动下载。

本机需要 Python 3.10+、Git 和 Docker Desktop。安装依赖见前文；LightRAG 固定使用官方 v1.5.7 镜像，附加本项目适配入口 `deploy/lightrag/codex_server.py`，默认仅监听本机。

`LLM_MODEL=disabled-codex-external` 是上游配置解析所需的占位值，不是需要下载的模型。服务主动拒绝生成调用，不需要 OpenAI API Key，也不下载 Qwen。Codex 自身的操作使用其当前登录方式和套餐额度。

## 6. Codex 通过 MCP 整理和查询

你可以直接说：“整理 Inbox，保存实际内容，提取有证据的实体关系并入库。”

工具流程：

1. `list_inbox`、`read_x`、`read_document`：实际阅读来源。
2. `record_decision`、`archive_source`：记录 Codex 的判断并下载归档。
3. `save_knowledge_card`：保存 Codex 编写的卡片及 `knowledge-graph` JSON；初始排除索引。
4. `finish_capture`：核对完成后发布卡片并保留原始采集记录。
5. `submit_curated_knowledge`：默认预览，`apply: true` 才提交。
6. `knowledge_status`：确认入库任务 `processed`；queued/processing 不代表完成。
7. 如用户要在阅览网页看到新卡片，索引成功后运行 `scripts/memory.py reader prepare` 更新独立的本机阅读快照；索引完成不代表阅览快照已更新。
8. `search_knowledge`：Codex 提供检索问题和高层主题、实体关键词，取回文档片段、关系和引用，然后由 Codex 回查原文并回答。

MCP 不会反过来调用 Codex，也不读取 Codex 登录令牌。文档理解、提取关系和最终生成答案都在当前 Codex 会话中完成；后台只有下载与嵌入计算。

命令行也可使用同一接口：

```powershell
.\.venv\Scripts\python.exe scripts/memory.py sync
.\.venv\Scripts\python.exe scripts/memory.py sync --apply
.\.venv\Scripts\python.exe scripts/memory.py status
.\.venv\Scripts\python.exe scripts/memory.py query "有哪些专利相关工具？" --high-keyword "专利" --low-keyword "中国专利.skill"
```

`query` 只返回证据数据，不自动生成答案。未传关键词时只做向量检索，不调用模型生成关键词。

### 按需维护主题综述

同一主题需要反复跨卡片比较时，经用户要求在 `reports/` 维护一张综述。先找已有综述，再用 `search_knowledge` 和 Inbox 检索补齐证据。查询时可直接复用综述的比较框架和已核对结论，作答前回查决定结论的正式卡片及来源。主题综述是派生分析，放在正式卡片索引之外。

写综述时记录结论、适用条件、证据范围和核对日期，每条关键判断链接到支撑卡片。用户要求整理的新资料改变现有综述中的选型、限制或证据状态时，更新受影响的结论；其余资料继续按常规流程处理。复用时检查支撑卡片仍存在且是有效的正式卡片；遇到删除或更正，暂停引用受影响的结论，在下一次获授权维护时修订。

首个主题见 [机器人强化学习从仿真到实机](../reports/robotics-sim-to-real.md)，覆盖 Microduck 和 Jumper 的训练、导出与部署选型。

需要在阅览页显示的综述，在 front matter 标记 `record_kind: topic_summary`、`reader_include: true` 和 `related_cards`。全部关联卡片有效时，阅览页显示原综述；部分卡片被删除或屏蔽时，改为展示剩余卡片的现有摘要，并隐藏基于完整资料集的原正文；没有剩余有效卡片时不显示该综述。恢复卡片后，它重新纳入剩余卡片摘要；全部关联卡片恢复后，原综述正文重新显示。此动态视图不改写 `reports/` 文件，也不自动生成新分析。修改综述文件后运行 `scripts/memory.py reader prepare`。综述在阅览页单独显示，不进入 LightRAG 卡片索引。

### 关系、来源和索引更新

正式卡片中的 `knowledge-graph` 块由 Codex 在阅读来源后编写，节点使用稳定 id、label、type；每条边包含 source、target、relation、evidence 和 status。status 为 verified、source_claim 或 analysis，分别表示核实事实、来源自述或分析判断。没有关系块的卡片可做向量检索，但不会自动生成关系。

LightRAG 的图存储是无向的；适配层将原始关系方向、谓词、证据状态和各来源路径保存在描述中，不把显示的一条边简化为单个事实。跨卡片共享实体保留多份来源。

内容有变化时，每次同步按全部正式卡片重建一个独立索引，成功后原子切换。提交前会比较当前已处理索引与正式卡片的完整路径和 SHA-256 清单；清单完全相同且活动索引为 `processed` 时，直接返回当前版本，不重复计算嵌入。更新和移除卡片时再次同步即可，无需手工删除旧文档。失败保留上一份可用索引；中断任务显示 interrupted，重新提交会使用新目录重建。旧索引不自动删除，防止丢失恢复依据。

阅览器删除正式卡片时，会扫描其他正式卡片中的目标相对路径。仅自动移除 `Related Projects`、`Relation To My Research` 或对应“关联/相关”章节里独立指向该卡片的列表项，并将原行及前后校验值保存在删除清单；事务回滚或恢复目标卡片时按校验值还原。路径出现在正文或无法安全拆分的列表项时，删除会停止并报告位置，避免误改正文或留下确定的失效引用。新建关联应在上述章节使用“一行一张卡片”的相对路径链接，便于自动维护。

如果关联清理改变了后续排队卡片的 SHA256，服务端只会在删除清单中的 SHA256 变更链与当前文件完全吻合时刷新排队任务的校验值；其他变化仍要求刷新页面后重试。

删除事务还会检查 `.playwright-mcp/page-*.yml`。页面快照中出现目标路径或卡片标题时，快照及时间相邻 10 秒内的截图随事务移入回收站；回滚或恢复时还原，永久清理时一并删除。对已删除的旧卡片做历史清理时，应删除仍命中该卡片的旧快照，并重新同步完整正式卡片集，使本地图谱和 LightRAG 不保留已清理关联。

WebUI 用于查看已入库文档和 LightRAG 图谱。其自动上传、关系修改和聊天生成入口不属于本工作流；请从 Codex 调用 MCP。服务已禁用常规生成与自动文档处理接口。

## 7. 预览、备份与当前状态

`memory.py graph` 将正式卡片关系数据导出到 `storage/graph/graph.json`，仅用于重建和核对。统一阅览服务由 `start.cmd` 在 `http://127.0.0.1:8763` 提供卡片浏览、受校验的删除及回收站（支持搜索、分页、恢复和逐条或全部清理）；恢复会校验原位置，重建本地图谱并同步完整 LightRAG 卡片集，成功后才从回收站移出，失败回滚并核对索引；删除任务状态保存在 `storage/delete-jobs/`，审计记录保存在 `storage/deletion-log.jsonl`。永久清理会移除回收站中的卡片和已收纳来源，以及含这些卡片的非活动 LightRAG 快照；当前活动索引、其他快照和不含正文的审计记录保留。正式 LightRAG 图谱由同一份关系数据加嵌入索引构建，不再由后台模型二次抽取。

`storage/` 和 `.venv/` 不提交 Git。Markdown 由 Git 保存；实际代码、媒体、嵌入模型和索引需另外备份整个 `storage/`。单独克隆知识库不能恢复它们。

本机已完成下载和部署：BGE-M3 1024 维嵌入、LightRAG 服务、MCP 注册及连接均正常。已将 patent-disclosure-skill 正式卡片入库，形成 4 个实体、3 条关系；文档页显示已完成，图谱页显示对应节点与边；MCP 检索返回正文、关系和分类目录中的来源路径。服务重启后非空检索仍正常，重复提交未新增卡片。生成模型调用保持禁用。

本次只整理并入库 1 张已有示例卡片，未批量处理其他收藏。多卡片的大规模性能、异常断电和所有来源网站的兼容性未全面验证。下载日志与部署状态记录在 `storage/runtime/`。

官方参考：[LightRAG](https://github.com/HKUDS/LightRAG/tree/v1.5.7)、[Codex MCP](https://learn.chatgpt.com/docs/extend/mcp)、[gallery-dl](https://github.com/mikf/gallery-dl)、[trafilatura](https://trafilatura.readthedocs.io/)、[SingleFile](https://github.com/gildas-lormeau/SingleFile)。
