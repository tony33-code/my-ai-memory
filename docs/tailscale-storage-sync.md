# Tailscale + Syncthing 存储同步

`storage/posts/` 和 `storage/web/` 是本机归档目录，不进入 Git。Syncthing 通过 Tailscale 在设备间传输文件；仓库根目录的 `storage-sync-index.json` 由 GitHub 保存，记录相对路径、文件大小和 SHA-256，用于同步前后核对。索引排除 Syncthing 的 `.stversions` 历史版本目录和同步根目录内的 `.stfolder` 标记目录；它们属于设备本地同步管理数据，不是归档内容。

## 一次性配置

1. 两台设备都登录 Tailscale，并确认设备之间可达。跨账号设备需共享设备并允许 TCP 22000。`tailscale ping <对端>` 可查看直连或 DERP；DERP 可用但可能较慢。
2. 两台设备都运行 Syncthing。各自在 **Connections / Sync Protocol Listen Addresses** 仅监听自己的 Tailscale IPv4，例如 `tcp4://100.x.y.z:22000`；对端地址填写 `tcp4://<对端 Tailscale IPv4>:22000`。
3. 关闭 Syncthing 的 Global Discovery、Local Discovery、Relays 和 NAT traversal。防火墙仅允许 Tailscale 网段访问 TCP 22000。管理界面 8384 只监听本机，不要公开。
4. 在两台设备添加相同的两个文件夹 ID，路径分别为仓库内的 `storage/posts/` 和 `storage/web/`；类型选 **Send & Receive**，共享给对端。开启 **Simple File Versioning**，保留 10 个版本。正常情况下暂停文件夹，只在同步时临时恢复。

不共享整个 `storage/`：其中还包含本机 LightRAG 索引和运行状态。Syncthing 公共中继关闭后，Tailscale 本身仍可能使用 DERP；相关设置见 [Syncthing 连接文档](https://docs.syncthing.net/users/config.html#listen-addresses)、[防火墙文档](https://docs.syncthing.net/users/firewall.html)和 [Tailscale 连接类型](https://tailscale.com/docs/reference/connection-types)。

## 启动与故障定位

采用 Git + Tailscale/Syncthing + 本机重建索引的方案：Git 同步代码、正式卡片和 SHA-256 清单；Syncthing 只同步 `posts`、`web` 原始内容；GitHub 项目由各机按卡片固定 commit 恢复，含子模块和 LFS 校验；LightRAG、Ollama、虚拟环境、密钥、回收站和任务队列均留在各自机器，不直接文件同步。

同一时间只在一台设备整理或删除资料。切换设备前完成 Git 提交/推送（由用户明确要求）、原文同步和清单验证；另一台拉取同一提交后再运行 `start.cmd`。这使卡片版本和原文版本一起验收，避免两个设备同时改写同一来源。不要用 Syncthing 同步主仓库的 `.git`、归档 `mirror.git` 或运行中的数据库。

Syncthing 作为独立应用运行，建议使用其系统登录自启动方式；应用启动脚本不管理同步服务或设备互信。运行 `start.cmd` 前，先在 Syncthing 确认两个文件夹均为 **Up to Date**。启动会直接复用现有的校验命令：

```powershell
.\.venv\Scripts\python.exe scripts/storage_sync_index.py verify
```

如果缺文件、出现冲突副本、未登记文件或哈希不同，启动会列出并停止，不改写清单；先完成文件同步或按后文明确接受合法变更，再重试。本机全部文件通过时允许离线使用，这不表示两台设备均已验收。首次在新设备仍需安装 Tailscale、Syncthing 并完成设备互信和文件夹共享，设备私钥和 API Key 不通过 Git 复制。

启动完整输出保存在 `storage/startup-logs/start-*.log`，Syncthing 自身的运行日志由其应用管理。旧 `github-snapshot` 归档恢复时，原清单另存 `manifest.github-snapshot.json`，原 ZIP/解压文件保留；新清单只有通过 Git、LFS 和子模块检查才标为完整。LightRAG 等待当前提交版本成为 `processed`，失败保留旧活动索引，不将“接收成功”当作启动验收完成。

## 首次建索引

在包含完整归档的设备，从仓库根目录运行：

```powershell
.\.venv\Scripts\python.exe scripts/storage_sync_index.py init
.\.venv\Scripts\python.exe scripts/storage_sync_index.py init --apply
```

检查 `storage-sync-index.json` 后，按日常 Git 流程与相关 Markdown 记录一起提交、推送。该命令不会自动提交或推送。另一台设备先拉取最新提交，再运行 `verify`；首次同步时缺失文件是预期差异。

## 每次同步

1. 两台设备的同步文件夹保持暂停。先在有新归档的设备运行 `update` 预览，再运行 `update --apply` 更新索引；把索引和相关 Markdown 记录提交、推送。另一台设备拉取最新 Git 提交。
2. 如果两台设备在上次同步后都新增了不同文件，按顺序合并索引：设备 A 更新、提交并推送；设备 B 拉取后运行 `update` 预览并应用本机新增项，再提交并推送；设备 A 再拉取。然后两边都运行 `verify` 并查看差异。
3. 确认差异符合预期后，在两台设备恢复 Syncthing 文件夹。等待两个文件夹都显示 **Up to Date**，在两台设备分别再次运行 `verify`。只有两边都通过，才算归档内容一致；随后暂停文件夹。
4. 如果同一路径在两台设备上内容不同，先暂停同步并备份两份内容，人工选定或合并。不要直接接受哈希变化；选定版本在两边一致后，运行 `update --accept-change <storage/posts/.../file> --apply` 更新索引，再提交并推送。

缺失的已登记路径会保留在索引中，避免把单机缺文件误判为删除。索引默认只添加新路径；同路径哈希变化需要显式接受。Syncthing 的块级校验减少重复传输，脚本的整文件 SHA-256 用于最终验收。

## 常用命令

```powershell
# 检查本机和索引的差异
.\.venv\Scripts\python.exe scripts/storage_sync_index.py verify

# 预览新增、缺失和哈希变化；确认新增后再应用
.\.venv\Scripts\python.exe scripts/storage_sync_index.py update
.\.venv\Scripts\python.exe scripts/storage_sync_index.py update --apply

# 确认某个既有文件确实改写后，单独接受其新哈希
.\.venv\Scripts\python.exe scripts/storage_sync_index.py update --accept-change storage/posts/example.md --apply

# 文件已按仓库流程正式删除后，从索引移除
.\.venv\Scripts\python.exe scripts/storage_sync_index.py forget storage/posts/example.md --apply
```

`forget` 会要求输入 `FORGET`；更新索引后仍需按日常流程提交、推送。实际归档文件始终不上传 GitHub。
