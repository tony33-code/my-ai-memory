# Inbox 整理与入库过程记录

- 日期：2026-10-16
- 工作区：C:\workspace\my-ai-memory
- 状态：Inbox 整理和 LightRAG 入库均已完成；1 条登录受限网页保留在 Inbox
- 目的：记录处理步骤、耗时、失败现象及可执行的优化方向，便于后续复盘。
- 约束：不提交/推送；已完成来源移出 Inbox 但保留在分类目录；无法确认附件或目标时留在 Inbox。

## 当前进度

- 初始 Inbox：24 条，包含 23 条 X 和 1 条网页。
- 已完成并移出 Inbox：23 条；形成 20 张正式知识卡片。多条同主题收藏合并到同一张卡片，原采集记录和来源材料保留在分类目录及 `storage/`。
- 仍在 Inbox：`inbox/2026-03-05-154100-web-web-link.md`。匿名访问只返回登录应用外壳，浏览器跳转到手机号/SMS 登录，原记录没有正文；已记为 unresolved，不能据 URL 推测内容。
- 视频和代码归档边界：可保存的 X HLS 视频已按清单拼接并做 MP4 box 结构检查；没有 ffmpeg/ffprobe，未做解码播放校验。七个 Skills 仓库的固定 commit 快照及所需 LFS 对象已保存，但没有 Git 历史、分支或标签。
- LightRAG 新快照 revision `a18387b4db11ae03cbb51e066707613ec916b67243f2a1d5607982c7de92f7f3` 已于约 19:27（UTC+8）变为 `processed` 并 active：20 份文档、76 个实体、68 条关系，嵌入模型 BGE-M3。旧快照已完成切换。
- 本报告以下分阶段记录保留当时的进度快照；如与本段冲突，以各条目时间和本段最新核对状态为准。

## 处理记录（阶段性快照；最终状态见顶部和后续追加）

| 阶段 | 观察 / 结果 | 用时 / 状态 |
|---|---|---|
| 读取 Inbox | MCP 与本地文件均读到全部待处理记录；Inbox 的原始内容只有链接与 DingTalk 来源元数据，没有备注正文。 | 完成 |
| X 页面读取 | read_x / gallery-dl 有来源读取失败。Playwright 打开 X 的作者状态页可读取正文；17 条状态页的批量正文采集约 46 秒，约 2–3 秒/页。 | 完成；页面需等 hydration |
| X 页面路径 | /i/status/{id} 返回页面标题元数据但 DOM 正文、附件为空；使用 /{author}/status/{id} 才能读取实际帖子。部分页面第一次读为空，重访并等待可见文本后恢复。 | 已绕过 |
| X 媒体计数 | Xuhuicai 决策记录预计 21 张图，DOM 实际找到并成功下载 22 个独立附件；归档清单报告 complete。 | 计数差异待在卡片/决策中更正 |
| 导入 URL 构造错误 | PowerShell 插值把变量后接问号的 URL 解析错误，导致导入 URL 变成 /status/=46；归档器报 X 仅支持单条 status URL。 | 已修正：导入 JSON 使用标准 /status/{id}；原始发现 URL 仍保留 ?s=46 |
| X 图片/视频归档 | 3 条首批（Dongxi、Xuhuicai、GTAZion）约 19.5 秒；下一批 3 条约 19.5 秒；最后 3 条约 10.2 秒。工具回报 complete，图片有 SHA256；7998l201 文章直链 MP4 已归档。 | 9 条附件归档成功，卡片尚未完成 |
| X 视频播放地址 | X 页面最初只暴露封面、没有 DOM src。播放后网络列表可看到 HLS .m3u8 与 .m4s 分段；目前未把这些分段合成为视频文件。Yupi、Michael、Xkaka 的帖子附件因此不能算完整。 | 待找本机可用合并工具；未谎报完成 |
| GitHub MCP 速度 | Alchain 仓库归档调用超过 6 分钟未返回。可见本地 Git 进程正在运行 fsck --connectivity-only 与 commit-graph verify；镜像目录已生成。进程随后退出，但 MCP 调用仍未返回。 | 待确认仓库 manifest 和调用最终状态 |
| 评论区检查 | 根据用户补充，评论区需检查原作者补充、重要纠错、资源链接和关键回复。已暂停逐条翻 23 个页面的广泛扫描，改为优先筛查高价值长文/项目帖可见回复；评论区正文需要与原帖分段保存。 | 进行中；未完成全量扫描 |

## 中途待保留清单（19/24 阶段快照，不代表当前状态）

以下是处理到 19/24 时的暂存清单；Xkaka、Michael、Yupi 和 Skills 汇总随后已完成，最终仅登录受限网页保留在 Inbox。

- 网页 https://ncrcrwd.ncmi.cn/ 跳转到登录页；Inbox 无正文，未能核实内容。
- Xkaka 的 Google Playground 发布/Unity 合作说法暂未找到一手证据，且附带视频尚未归档。
- Michael Andregg 的果蝇神经连接组/MuJoCo 来源有视频与连续讨论；当前未保存视频或完整线程。
- Yupi 的滚动动画术语帖子附带视频，目前只找到封面和 HLS 播放流，尚未生成可校验的本地视频。
- 其他需逐条根据归档结果更新。

## 优化建议（基于本次测量，待实际验证）

1. X：先批量抓作者状态页原文、所有可见图片/视频地址和已加载评论；仅对高价值评论继续打开线程。避免 /i/status 路由，并在空 DOM 时重试一次。
2. 归档：一批下载附件可以并行，但同一张卡片的 finish_capture 必须串行。
3. GitHub：当前归档流程会在检查 manifest 之前启动 mirror clone。已存在完整固定 commit 快照时，优先核对本地清单并直接构造归档 bundle；如修复 MCP 归档器，应把完整快照/缓存检查前移到 clone 之前。
4. 入库：先完成卡片与来源迁移，再一次性 submit_curated_knowledge(apply: true)，最后用 knowledge_status 等待 processed。

## 后续追加

处理继续进行时，按时间顺序追加新的归档结果、卡片路径、评论发现、耗时和阻塞原因。

## 2026-10-16 后续记录

### 评论区抽查

- 已把评论区检查作为正式处理步骤，而不是只看帖子主文。
- 首轮可见回复扫描已保存 12 条 X 页面快照，尚未完成余下来源，也未将评论写入正式卡片。
- Dongxi 论文目录评论中出现一条“LLM x AI 论文知识库”资源分享，需核对并保存评论链接。
- Microduck DIY 帖下发现作者 yishan 的后续训练教程回复；该回复同时出现“NVIDIA 收购 Hugging Face”的表述，必须当作来源自述/可能玩笑，不当成事实。
- OpenStock 帖下有回复指出 Finnhub、Gemini、Adanos、邮件及定时任务需要分别配置 API/账号；需回到归档 README 核实后再写入项目卡。
- GTAZion 订阅教程评论提供个人地址填写和礼品卡购买经验，属于他人自述，不作为已验证步骤或推荐。
- Michael Andregg 首帖在同一线程中有作者连续补充：提到 91% 行为准确率、神经元映射限制和后续博客链接。这些内容比单独首帖重要，需先保存完整线程及直接来源。
- 以上评论发现尚未完成来源回查和卡片更新。

### GitHub 归档诊断

- Alchain 的 GitHub MCP 调用已生成固定 commit 2571ee0a9a0467c4d99e935ea9e0fadda19210b0 的 complete manifest；其混合归档调用仍因等待 Chengyi 仓库而未返回整体结果。
- Chengyi 仓库的 git ls-remote 在 1.4 秒内返回，但列出约 30 个分支（含多个 agent/claude 分支）；archive_source 正执行全历史 mirror clone，约 8 分钟仍在运行。初步瓶颈是全分支/全历史克隆工作量，而非 GitHub refs 查询。
- 在任何本地重试前先检查该 clone 是否完成和 manifest 是否存在，避免重复下载或同时写入同一 mirror。

### 评论抽查与记录补充（2026-10-16）

- 对 Dongxi、OpenStock、Alchain、Chengyi、LingBot-Map、USD BRep 的高价值帖检查了首屏可见回复，并将重要补充写入 storage/posts/x-{id}/comment-context.md；Dongxi 与 Alchain 的帖文 manifest 已附评论上下文路径和 SHA256。
- Dongxi 回复提供 NotebookLM 知识库链接；OpenStock 回复的 API 配置提示与归档 README 的集成和环境变量说明核对；LingBot-Map 回复对 LiDAR/ARKit 精度提出个人测试异议；USD BRep 作者的后续功能/许可说明还要与固定 commit README/LICENSE 核对；增长、涨粉等评论均只保留为自述。
- 本轮评论读取采取重点帖单页抽查，5 个项目帖约 19 秒，Dongxi/OpenStock 线程约 11 秒；未对所有收藏的全部评论做穷举。
- GitHub 工作区已有大量未提交修改与新文件；本轮仅新增归档侧车/知识卡和过程日志，不覆盖或清理既有编辑。
- 后续优化：把评论抽查列为处理节点；每条只记录与正文有关的作者补充、关键纠错或可用资源链接，按需附回复直链与 SHA256。
### 额外评论回查（2026-10-16）

- Microduck DIY 帖作者在回复中发布了完整训练/仿真文章，含 PPO、MuJoCo、checkpoint、ONNX 和验收流程；已在原卡片追加摘要并保存回复链接。开篇“NVIDIA 收购 Hugging Face”没有核实依据，标记为可能玩笑，不作事实。
- Xuhuicai 订阅帖评论中有人报告地区切换时缺少付款方式 None，另有人称 Google 邮箱可用；两项均为个体自述，原因与当前有效性未确认，已保存回复直链。
- Tspy 六个月路线的可见评论主要是泛泛反应，没有补充纠错；原文链接到英文作者 @DeRonin_ 的文章：https://x.com/DeRonin_/status/2095180126359105955。
### 源码快照路径错误与修正（2026-10-16）

- 第一次 finish_capture 对 Chengyi、LingBot-Map、USD BRep 报 manifest 不存在；检查后发现生成清单时把相对路径再次按绝对工作目录长度截断，导致 storage/repositories 前缀丢失。原始 Inbox 记录未移动。
- 已修正 3 份 manifest 的 manifest/source_archive/readmes 路径及 archive.json 引用；源 ZIP、源码树和 commit 数据完整，准备重试 finish_capture。
- 随后 graph.cards 校验又拒绝把仅有 source_tree 的 manifest 当作 GitHub 归档，因为旧校验只对 kind: github 检查 mirror 路径。为保留语义且让卡片能校验源码快照，三个清单改为 kind: github-snapshot，并把 content 指向源码树；archive_mode、仓库 URL、commit、ZIP 哈希和 history_archived=false 均保留。- 修正过程中发现 JSON 清单此前没有预定义 content 字段，首次 Add-Member 操作需要显式新增该属性；已补写并用 Test-Path 确认三份源码目录存在。
### 归档耗时和剩余条目（2026-10-16）

- 当前已完成 Inbox 记录：19/24（原有 Microduck 5 条 + 本批 14 条）；完成项已移动至 robotics/papers/tools，原文、附件和采集 provenance 保留。
- OpenStock archive_source 调用耗时 258.9 秒。调用前仓库已有相同 commit 的 complete manifest；最终没有重复生成历史，也没有改变代码归档，但返回等待很长。建议后续流程在已有 complete manifest 时先本地验证并构造复用 bundle，避免再次等待长 MCP 请求。
- 仍待处理 5 条：1 条登录门槛网页、3 条视频内容未完整归档的 X、1 条引用 7 个 GitHub 仓库的 Skills 清单。接下来先尝试直接流媒体下载；未能保存全部关键媒体或仓库的继续留在 Inbox。
### X 视频与 `read_x` 失败诊断（2026-10-16）

- 对 Yupi、Michael Andregg、Xiaoying 三条 X 记录并行调用 `read_x`，总耗时约 6.8 秒；三条均返回“未获取目标推文正文”，未把标题或回复误作原帖正文。
- CUA Chrome 新开页和读取页面各超时 30 秒；改用 Playwright MCP 后，X 页面导航约 1.7 秒、正文与首屏评论 DOM 读取约 0.5 秒。评论可见范围有限，未登录页面提示“查看所有回复”，因此只保留确有价值的作者补充并注明非全量。
- Yupi 帖附视频未随 gallery-dl 返回。直接读取 X `video.twimg.com` HLS：主清单 0.58 秒（577 B），960×720 变体清单 0.85 秒（507 B）；初始化片段和 3 个 `.m4s` 片段分别约 0.56–0.79 秒，合计下载约 3.2 秒。
- 按 HLS `EXT-X-MAP` 与 3 段媒体顺序拼接为 `storage/imports/x-2107735426769551691-hls/video.mp4`（340,200 B；SHA256 `C8EF1CC9152F2E55946473D322B0D7C1CBD8969A46CDC0BF0EB94F6A88781CF4`）。MP4 顶层 box 边界将做结构检查。当前 PATH 无 ffmpeg/ffprobe，不能执行解码级播放校验；原始清单、初始化片段和所有分片均保留。
- 评论抽查发现作者指向 Motion 官方滚动动画文档，已保存回复 URL，并核对该文档的 scroll-triggered/scroll-linked 类型及代码示例。第三方回复仅为观点，不升格为事实。
- 降速点：优先用 Playwright MCP 读取 X 的可见 DOM，避免 CUA Chrome 超时；`read_x` 仍是首选批量抓取，但 gallery-dl 对这三条记录失败时应快速回退，而不是重复等待；视频分段下载并行化可进一步缩短时间。本次未安装新工具。

### Yupi 滚动动画帖归档完成（2026-10-16）

- 使用 X 页面可见正文、时间及首屏回复确认内容；gallery-dl `read_x` 未返回原帖。评论只看到作者附带 Motion 官方文档的回复和一条观点性评论，已在 `storage/posts/x-2107735426769551691/comment-context.md` 保留直链。作者短链跳转到 Motion React scroll animation 官方文档。
- HLS 视频完整抓取：1 个 init + 3 个媒体分片；拼接 340,200 B，SHA256 `C8EF1CC9152F2E55946473D322B0D7C1CBD8969A46CDC0BF0EB94F6A88781CF4`。检查到 ftyp/free/moov、每个媒体段的 moof/mdat box 边界与文件末尾对齐；无 ffmpeg/ffprobe，未做播放解码检查。
- 首次生成的导入 JSON 把 `\n` 写成了字面字符。审阅归档 Markdown 时发现并修正为真实换行，重建有效归档；旧的错误 manifest 标记为不完整并注明替代路径，没有删除来源文件。最终源贴和视频归档 complete，卡片 `tools/scroll-animation-terms-for-ai-coding.md` 已审阅完成，采集记录移入 `tools/`，状态 processed。
- 当前总计 20/24 已完成；余 4 条：一条登录门槛网站、一条多仓库 Skills 清单、两条视频 X 帖。`read_x` 对三条 X 记录批量调用仍失败；需按内容主体逐条回退浏览器，避免把未核实条目标成完成。

### Inbox 收尾、Skills 清单与 GitHub 归档瓶颈（2026-10-16）

- 完成 Michael Eon 虚拟果蝇论文卡 `papers/eon-virtual-embodied-fruit-fly.md`；X 文章和 720p HLS 音视频归档在 `storage/posts/x-2030764512488677736/c3b7c1b54dc5ac0d/`。未执行视频解码校验。
- 完成 Google Playground 项目卡 `tools/google-playground-ai-game-platform.md`；固定 commit 源快照与 1080p HLS 视频均已保存。首次 `finish_capture` 因归档器 URL 大小写与原 Inbox URL 不一致而失败；改用原始 URL 精确匹配后成功。
- 完成 Xiaoying 的视频制作 Skills 汇总卡 `tools/ai-video-production-skills-saas-workflow.md`。X 图片、帖子可见评论链接和浏览器渲染后取得的微信公众号文章文本分别存档；微信图像资源没有保存。评论/引用推文只按可见内容记录，不把作者自述当独立验证结果。
- 核对 7 个 GitHub 仓库的 README、目标 Skill 文档和固定 commit。清单标题声称的 10 项中有重复/错链：Remotion 仓库未找到所称 `ffmpeg-skill`；`alwaysmavs/agent-skills` 固定版本只有 3 个技能，两个清单行都指向同一翻译技能。其余仓库按归档 README 和目标文件描述；没有运行仓库代码。
- 7 个 codeload 快照下载约 42.06 秒，解压约 46.33 秒；处理 Git LFS 后共 20,429 个文件、约 1.285 GB。HyperFrames 快照曾含 175 个 LFS 指针路径，所需对象已抓取并通过 `git lfs fsck`；替换后扫描未发现残留指针。检查未发现 `.gitmodules`。这是固定 commit 的源码快照，不是完整 Git 镜像或历史归档。
- GitHub MCP 的耗时根因：`scripts/aimemory/archive.py::archive_repository` 在检查完整 `manifest.json` 是否已存在之前就启动 `git clone --mirror`。即使 codeload 快照和目标 commit 已齐全，仍会重复拉取完整历史。针对 Xiaoying 归档，MCP 请求等待约 3 分钟后启动了冗余克隆；确认后仅取消该克隆，调用返回空 stderr 的 Git 操作错误，未留下 `mirror.git`，锁已释放。
- 回退路径：用本地 `.venv\Scripts\python.exe` 对已归档 X JSON 执行 `archive_post`，约 0.7 秒；验证 7 份仓库 manifest 与 X manifest 后写入完整 job bundle，再由 `finish_capture` 完成迁移，约 0.3 秒。没有重抓历史或删除来源。
- 可执行优化方向：先用轻量 `git ls-remote` 核对远端 HEAD/commit，再查本地完整快照 manifest；当 commit 一致且快照完整时直接复用并组装 bundle，只有缺少快照或 commit 不符时才克隆历史。此轮只记录诊断和回退流程，未修改归档器代码。
- LightRAG 入库慢点（19:26，UTC+8）：容器日志显示新快照在建立空索引后要嵌入 76 个实体向量、68 个关系向量和 178 个文本块向量（共 322 个）；当前 `EMBEDDING_BATCH_NUM=1`、`EMBEDDING_FUNC_MAX_ASYNC=1`、`MAX_PARALLEL_INSERT=1`。Ollama `/api/embed` 请求持续返回 HTTP 200，最近调用约 0.32–0.43 秒；当时 Ollama 容器约 391% CPU / 1.3 GiB 内存，LightRAG 约 5% CPU / 263 MiB，说明嵌入正在推进，不像服务挂起。尚未确认最终总耗时。
- 日志还出现 `summary_context_size(12000) should not be greater than max_total_tokens(6000)` 配置警告；本次未见它导致失败。可评估在可控的小批次复盘里增大嵌入 batch、适度提高 embedding 并发/并行插入，并单独处理该 token 配置警告；本次不改运行参数，避免未测配置影响现有服务。
- 网页阻塞复核：`https://ncrcrwd.ncmi.cn/` 的匿名 HTTP 请求约 0.38 秒即返回 7,157 B 应用外壳；Playwright 渲染后跳到 `/login`，出现手机号和短信验证码登录。Inbox 无可供总结的正文，故保留为 inbox/unresolved。
- 收尾核对：MCP `list_inbox` 返回 1 条 status `inbox` 的 unresolved 网页记录，`list_knowledge_cards` 返回 20 张正式卡片；23/24 采集完成。`knowledge_status` 已确认 revision `a18387b4db11ae03cbb51e066707613ec916b67243f2a1d5607982c7de92f7f3` 为 `processed`，20 份文档、76 个实体、68 条关系；约从 19:22:52 到 19:27 完成，耗时约 4 分半。`.memory.lock` 不存在。

### 日志复核与瓶颈评估（2026-10-17）

- 当前状态复核：MCP 仍报告同一 revision 为 `processed`，20 份文档、76 个实体、68 条关系；`list_knowledge_cards` 为 20 张，Inbox 仅有登录受限网页一条。没有发现索引回退或新增待处理项。
- LightRAG / Ollama 瓶颈已用容器实际环境和 Ollama 请求日志复核：配置为 `EMBEDDING_BATCH_NUM=1`、`EMBEDDING_FUNC_MAX_ASYNC=1`、`MAX_PARALLEL_INSERT=1`，Ollama `OLLAMA_NUM_PARALLEL=1`，CPU 上限 4 核。索引日志记录 76 个实体、68 个关系、178 个文本块，合计 322 个嵌入向量；逐条日志恰有 322 次 `/api/embed` 请求，全部 HTTP 200。
- 这 322 次请求从 19:23:03 到 19:26:57（UTC+8）；请求耗时平均约 0.731 秒、中位数约 0.523 秒、最长约 10.36 秒，耗时总和约 235 秒。整次索引从约 19:22:52 到 19:27，约 4 分半；嵌入请求序列占主要时间，约占整体的 85% 左右。日志没有显示嵌入失败；此前采样见 Ollama CPU 约 391%，与“本机计算受限”相符，不像 GitHub/网络等待。
- 快照重建每次为新 revision 创建空工作目录，再对整份卡片集执行 custom-KG 插入；因此即使未来只改一张卡片，也可能重新嵌入全量内容。这是当前原子切换设计的成本，不是本次数据错误。长期优化可评估跨 revision 的嵌入缓存或增量索引，同时保留旧快照到新快照完整成功后再切换的保护。
- 优先优化顺序：①先把嵌入批次从 1 调高做小规模基准（例如 8，再比较 16），观察总耗时和内存；②维持并发为 1 做批次基准，因为 Ollama 已受 4 核限制且日志曾见近满载；只有批次测试后仍有 CPU 余量，再试 `EMBEDDING_FUNC_MAX_ASYNC`/`MAX_PARALLEL_INSERT` 的小幅并发。每次调参都需核对文档、实体、关系数量和检索结果。本次未改配置，也未运行调参测试。
- GitHub MCP 是另一项高影响但与 LightRAG 独立的瓶颈：已测到单次调用约 259 秒，另有超过 3–8 分钟的等待。代码顺序为先 `git clone --mirror`、后检查完整 manifest；当本地已有固定 commit 源快照时，直接本地复用比再次走 MCP 完整克隆快得多（本次 X post 归档约 0.7 秒，`finish_capture` 约 0.3 秒）。建议修复时先做 cache/manifest 命中检查，未命中再下载历史。
- 抓取和归档也有明确但较小的耗时：17 个 X 页面约 46 秒（约 2.7 秒/页）；Playwright 读取单页约 2.2 秒，优于两次 CUA Chrome 各超时 30 秒。7 个仓库 ZIP 下载约 42 秒、解压累计约 46 秒。它们是可观察的批次成本，但本次单次最严重等待仍是 GitHub MCP 镜像克隆和 LightRAG 串行嵌入。
- 日志完整性问题：多个中途章节保留了“待处理/视频未归档”等旧状态，容易与最终结果冲突；已将“待保留清单”标明为 19/24 阶段快照。端到端没有统一的逐条开始/结束时间，因此总流程瓶颈排序基于已测阶段，不能声称覆盖所有工作时间。
- 其他非阻塞项：`summary_context_size(12000) > max_total_tokens(6000)` 是配置警告，本轮同步成功且生成模型禁用；评论只检查了可见回复而非完整线程；HLS 已做结构校验但没有解码播放验证；固定 commit 源码快照不含 Git 历史。这些是结论边界，非已观察到的索引失败。
