# My AI Memory 工作约定

本仓库使用 Inbox 收集链接，Codex 调用工具下载、归档并整理 Markdown，LightRAG 负责索引、查询和图谱展示，再由 Codex 检索并回查来源。

## 当前功能边界

- 采集保存 URL、标题、来源、创建日期和可选备注/分享文本。
- 分析仅由用户请求触发；采集时不自动抓取网页、X 推文或 GitHub README，也不后台摘要、分类或生成报告。
- 处理时将收藏原文、已核实事实、分析判断和待核实内容分开记录，并保留可追溯来源。
- iOS 快捷指令目前只有配置文档；未在设备上安装或验收时，不得描述为已完成。
- 用户未明确要求时，不提交、推送或通过外部 API 写入资料。

## 内容归档与 LightRAG

- Inbox 采集脚本和 iOS 分享流程保持简单；正文抓取只在用户要求整理后执行。使用当前项目目录。
- Codex 负责判断、核实、总结和调度，可调用免费开源工具：Git 保存代码，gallery-dl 读取 X，trafilatura 提取网页正文；复杂页面可由浏览器配合 SingleFile 保存后导入。工具输出仍需核对，不把下载成功等同于事实核实。
- GitHub 优先使用归档 commit 的 README 总结定位、功能、安装、示例与限制；注明 README 自述。需要时再查实现。必须归档代码并记录 commit；子模块、LFS 未保存完整时不得宣称完整归档。
- 执行命令以 docs/content-workflow.md 为准：先 memory.py inbox 读取所有待处理条目，再 decide、archive、整理卡片、finish。无法确认目标或下载失败的条目继续留在 Inbox。
- 实际内容在 storage/；正式 Markdown 在分类目录；LightRAG 管理可重建的向量、关系图、查询与可视化。只有 record_kind: knowledge_card、status: processed、graph_include: true 的卡片允许同步，原采集记录和源码不进入索引。
- 优先使用 my_ai_memory MCP 工具。Codex 在当前会话中理解、总结、提取关系并回答；LightRAG 不调用生成模型，Ollama 仅运行免费的 BGE-M3 嵌入。不得读取或转用 Codex 登录令牌当作通用 API Key。用户要求整理并入库时可同步到本机 LightRAG；GitHub 提交/推送仍需明确要求。
- 用 submit_curated_knowledge 预览并提交，用 knowledge_status 确认 processed。完整索引成功后才切换，失败保留上一份；接收成功不代表索引完成。关系由 Codex 写入正式卡片的 knowledge-graph 块并逐条附证据。
- 阅览页点击删除后需再点击一次确认按钮才开始处理，不要求输入标题；事务开始后进度窗口可关闭，服务端继续处理。只允许处理已入库正式知识卡片。删除操作将卡片、未被其他卡片共享的原始采集记录与来源归档一起移入 `storage/trash/`；阅览器以独立页面展示回收站，提供搜索、分页、逐条或全部永久清理。永久清理需二次点击确认。恢复时校验原路径无冲突并校验文件，移回卡片及独占来源后重建本地图谱和完整 LightRAG 索引；索引成功后才从回收站移除。任一步失败都回滚到回收站并核对图谱与索引；无法完全回滚时标记为待恢复并允许重试。共享来源会保留。永久清理时，连同含目标卡片的非活动 LightRAG 快照一起删除，活动索引及其他快照保留。重建本地图谱时移除该卡片专属边和不再被引用的实体，其他卡片仍引用的实体与关系保留；LightRAG 新快照确认成功后才算删除完成，失败必须恢复卡片及已移动来源并重建本地图谱。
- 回答研究问题时优先 search_knowledge（或 memory.py query），由 Codex 提供主题与实体关键词，只取检索数据；最终回答由 Codex 根据 references 回查本地正式卡片和归档后生成；同时搜索未入库 Inbox。LightRAG 不可用时说明未查询服务，降级本地检索。推论和待核实信息仍要明确标注。

## 处理 Inbox

- 新采集记录以 `.md` 文件直接放在 `inbox/` 根层；文件名不得含 `/`，不要按年、月或日期建立子目录。
- 用户要求处理 Inbox 时，先清点并阅读所有 `inbox/` 下 `status: inbox` 的 Markdown 文件，再逐条分析。
- 只在实际处理期间将状态改为 `analyzing`；完成整理后改为 `processed`。低价值内容经用户要求或认可后改为 `archived`。
- 逐条打开原始链接；需要核实外部信息时优先查阅项目、论文或文章的一手来源。清楚区分收藏原文、已核实事实和分析判断；无法核实的字段标为“待核实”，不得根据链接标题臆测内容。
- X 收藏先读取正文并判断内容主体。介绍 GitHub 项目的，应沿推文中的链接或明确项目线索找到并核实对应仓库，以仓库代码和相关文档为实际内容保存目标，使用项目模板整理；保留推文 URL 作为发现来源，不另建只有导流内容的推文知识卡片，也不要求新增推文全文归档。已经保存的分享文本和用户备注仍需保留。
- 普通 X 图文以推文本身为内容主体，保存正文和附件后使用 X 模板整理。兼有项目介绍与独立观点/教程的内容同时保留必要的原创信息，并与项目卡片关联。无法读取且没有明确仓库线索、存在多个无法判定的候选仓库时，保留在 Inbox 待核实，不猜测目标仓库。
- 以最终内容主体选择知识卡片模板和分类，原 Inbox 记录的 `type` 仍表示最初采集来源。通过 X 发现的项目卡片同时注明推文 URL、核实后的仓库 URL、代码归档位置和 commit；同一仓库的多条推荐优先关联到同一项目卡片及代码归档。
- 有价值的内容按类型在 `robotics/`、`llm/`、`papers/` 或 `tools/` 创建知识卡片；GitHub 项目使用 `templates/project.md`，X 内容使用 `templates/x-post.md`，论文或一般网页使用 `templates/research-note.md`。
- 每张卡片保留原始来源 URL 和 Inbox 记录路径；已核实事实尽量附直接证据链接，分析判断明确标为判断或推论。
- 如果原始页面无法访问且 Inbox 记录没有足够正文，不要编造摘要或观点；将该条恢复为 `inbox` 并在最终结果中说明阻塞原因。
- 卡片完成后，将原 Inbox 记录移动到目标分类目录并更新状态；保留原始 URL 和备注。低价值内容保留在 Inbox 并标记为 `archived`，不要删除收藏。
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
