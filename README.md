# My AI Memory

个人研究资料库：**Inbox 收集链接 → Codex 通过 MCP 下载、归档、整理文档与关系 → 免费嵌入 → LightRAG 存储、检索和图谱 → Codex 回查证据并回答。**

## 本机使用

双击 `start.cmd` 启动本机服务并打开知识阅览页；如 LightRAG 页面要求 API Key，直接粘贴启动入口复制的本机密钥。运行 `start.cmd stop` 停止服务并保留资料。重新打开 Codex 聊天后可使用已注册的 `my_ai_memory` MCP。

多台设备同步 `storage/posts/` 和 `storage/web/` 时，可通过 Tailscale 连接 Syncthing 做双向增量同步，并用仓库里的 SHA-256 清单验收；实际归档文件不会上传 GitHub。配置流程见 [多设备存储同步](docs/tailscale-storage-sync.md)。
首次启动会自动准备 Python 3.12 虚拟环境和锁定依赖，并按知识卡片记录的固定 commit，以 `depth=1` 直接下载缺失的 GitHub 代码快照，避免先拉完整 Git 历史。若机器没有 `uv`，启动脚本会下载官方 Windows 程序并校验 SHA256。Git for Windows（含 Git LFS）和 Docker Desktop 需预先安装。X 帖子和网页原始归档不属于 GitHub 仓库代码；缺失时必须从 `storage/` 备份恢复，启动会列出具体路径。

Syncthing 独立运行；`start.cmd` 复用现有校验脚本，按 `storage-sync-index.json` 验证本机原文文件，副本完整时可离线使用。之后恢复 GitHub 固定 commit（兼容旧 `github-snapshot` 清单并保留旧证据）、导出图谱、确认当前卡片对应的 LightRAG 索引达到 `processed` 后开放阅览页。完整启动日志保存在 `storage/startup-logs/`。启动不会自动提交或推送 Git，也不会用新的清单掩盖缺失或哈希变化。

Codex 负责所有理解、提取关系和回答；本地仅运行免费的 BGE-M3 嵌入，不需要另外配置付费生成 API。

## 安装依赖

首次启动可直接运行 `start.cmd` 完成 Python 环境准备。也可在项目根目录手动执行：

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/setup.ps1
```

环境使用 Python 3.12；固定依赖版本和哈希都记录在唯一的 `requirements.lock.txt`。恢复 GitHub 归档可单独预览：

```powershell
.\.venv\Scripts\python.exe scripts/memory.py restore-archives --dry-run
```

- 手机收集：按 [iOS 快捷指令设置](docs/ios-shortcut-setup.md) 配置 AI Inbox，分享链接到 GitHub 的 `inbox/`。
- 电脑收集：运行下面的采集命令，保存到本地 `inbox/`：

```powershell
.\.venv\Scripts\python.exe scripts/capture.py https://github.com/OWNER/REPO
```

采集脚本支持标题、备注、分享文本和 `--push` 上传；完整参数见 `scripts/capture.py --help`。上传使用 `GITHUB_TOKEN` 和 `GITHUB_REPOSITORY` 环境变量；token 仅授权本仓库 Contents 读写，不写入资料或提交到 Git。

## 整理与查询

在 Codex 中打开本项目，可以直接提出：

- “整理 Inbox，核实固定版本文档，把有用信息和限制写进卡片，不复述 README，完成归档并入库。”
- “从知识库查找机器人强化学习项目，给出来源和未核实事项。”

Codex 负责阅读、判断和调度免费开源工具。GitHub 必须保存代码并记录 commit；X 先区分项目推荐和普通图文，再保存对应主体。只将审阅后的正式 Markdown 交给 LightRAG。

完整命令、下载方式和 LightRAG 部署见 [内容工作流](docs/content-workflow.md)。

双机交替整理、增改删同步和 Agent 只读访问的拟实施方案见 [生产与阅读分离开发设计](docs/producer-reader-refactor-design.md)。该文档是开发规格，尚未实现或完成双机验收。

知识阅览网页只有一个入口：`start.cmd` 使用 `http://127.0.0.1:8763`，提供卡片浏览、删除和回收站；Tailscale 外部访问沿用已配置的 HTTPS 入口与用户白名单。只读快照 API 仍需显式运行 `scripts/memory.py reader prepare`，并通过 `scripts/memory.py reader start` 单独启动；它不提供网页，不能与阅览服务同时占用 8763。启动不会整理 Inbox、下载来源或重建索引。使用范围和当前限制见 [阅读快照与 API 说明](docs/reader-startup.md)。双机生产权与自动同步尚未实现。

已读/未读使用网页与 Agent 共用的服务端个人状态，与生命周期共用统一事件，按 UTC 时间戳取最新，支持持久补发和各机应用确认。旧 localStorage 标记只在原浏览器兼容显示，阅览页不再提供导入按钮。接入方式与同步范围见 [阅读状态同步](docs/reading-state-sync.md)。跨设备传输仍需配置或手动导入/导出。

已读、生命周期、采集、内容版本、来源和设备执行状态的代码清点与统一目标规范见 [双机统一状态管理](docs/unified-state-management.md)。已接入统一事件、阅读兼容和生命周期事务；`memory.py state status` / `GET /api/v1/state` 提供统一查询，内容文件继续由原 Git/归档流程同步。共享生产权和完整 release 发布仍待实现。

常用入口：

```powershell
.\.venv\Scripts\python.exe scripts/memory.py inbox
.\.venv\Scripts\python.exe scripts/memory.py sync
.\.venv\Scripts\python.exe scripts/memory.py query "有哪些相关项目？"
```

`sync` 默认预览，`sync --apply` 才提交。服务接收不代表索引完成，须查询处理状态。

## 目录

```text
inbox/                    待整理收藏，Markdown 平铺存放
robotics/ llm/ papers/ tools/  分类知识卡片和原始采集记录
reports/                  按需生成的报告
templates/                采集、卡片和原文导入模板
scripts/                  采集、归档和知识库命令
deploy/lightrag/           LightRAG 部署配置
docs/                     内容工作流和 iOS 设置说明
storage/                  代码、原文、媒体及索引，不提交 Git
```

## 使用约定

- 采集只保存链接及可选分享文本；整理由用户请求触发。
- 无法访问或归档不完整的条目留在 Inbox；完成后保留原始记录和来源。
- 正式卡片明确区分来源自述、核实事实、分析判断与待核实项。
- Git 保存 Markdown，`storage/` 必须单独备份；克隆本仓库不能恢复未备份的实际内容。
- GitHub 提交和推送由用户明确要求后执行。

## 运行状态

已有实际项目代码归档和 README 整理样例。MCP、LightRAG 和免费本地 BGE-M3 已部署。已完成真实卡片入库、带引用的 MCP 检索、文档列表和图谱页面检查，重启后仍可检索。当前活动索引包含 62 张正式卡片、210 个实体和 193 条关系；另有 1 条登录受限网页收藏留在 Inbox。生成模型调用保持禁用。具体执行规则见 `AGENTS.md`。
