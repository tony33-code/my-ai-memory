---
type: github
status: processed
created: 2026-12-01
record_kind: knowledge_card
card_id: muselink
subcategory: 开发与设计参考
graph_include: true
summary: MuseLink 为 Muse 提供跨设备文件连接器，可按目录与令牌授权远程访问 Windows、Linux 和 macOS 主机。
key_points:
- 项目 README 列出 Tailscale Funnel、仅 Tailnet 可访问的 Serve，以及 Cloudflare 命名隧道三种 HTTPS 入口。
- 多个 Muse 可分别使用独立令牌、操作权限和目录范围；凭证以 SHA-256 哈希保存在本机。
- Windows 命令执行默认关闭；启用后使用写受限沙箱和本机审批，沙箱不隔离读取权限。
repositories:
- https://github.com/Aenvo/MuseLink
- https://github.com/aenvo/muselink
archive_manifests:
- storage/repositories/aenvo/muselink/versions/4343545ef30f5939a88e0ff9ce7329227723336e/manifest.json
discovery_urls:
- https://github.com/Aenvo/MuseLink
---

# MuseLink：面向 Muse 的多设备文件连接器

## 项目要点

MuseLink 是一个基于 Tauri 2 的桌面连接器。其 README 描述了让 Muse 通过加密 HTTPS 入口访问已授权的 Windows、Linux 或 macOS 电脑，可检索、列出、读取和写入授权目录中的文件，并管理多台设备。

README 列出三种入口：默认的 Tailscale Funnel（公网入口）、仅 Tailnet 内访问的 Tailscale Serve，以及绑定自有域名的 Cloudflare 命名隧道。多 Muse 连接使用独立专用令牌；令牌可分别限制操作和目录子树，支持停用、轮换或撤销。

## 限制

- 远程命令执行仅支持 Windows，默认关闭；启用后要求授权项目目录，并在写受限沙箱和本机审批下执行。README 明确说明该沙箱限制写入范围，但不隔离读取，读取权限仍取决于当前 Windows 用户。
- README 标注预构建程序未进行商业代码签名，macOS 包也未签名或公证；安装时可能出现系统安全提示。
- 本次核对了固定版本 README、许可证和归档清单，未构建或运行应用；产品能力与安全机制为项目文档自述。

## 来源

- Repository: https://github.com/Aenvo/MuseLink
- Discovery URL: https://github.com/Aenvo/MuseLink
- Capture record: tools/2026-11-30-114118.md
- Archived code: storage/repositories/aenvo/muselink/mirror.git
- Captured commit: 4343545ef30f5939a88e0ff9ce7329227723336e
- README: https://github.com/Aenvo/MuseLink/blob/4343545ef30f5939a88e0ff9ce7329227723336e/README.md
- Checked: 2026-12-01; manifest complete, no warnings or submodules, no Git LFS pointer files
- License: MIT; third-party component notices are in THIRD_PARTY_NOTICES.md

## Knowledge Graph

~~~knowledge-graph
{
  "nodes": [
    {"id": "project:aenvo/muselink", "label": "MuseLink", "type": "project"},
    {"id": "tool:muse-connector", "label": "Muse connector", "type": "desktop_connector"},
    {"id": "service:muse", "label": "Muse", "type": "assistant"},
    {"id": "network:tailscale-funnel", "label": "Tailscale Funnel", "type": "network_entry"},
    {"id": "security:windows-command-sandbox", "label": "Windows command sandbox", "type": "security_control"}
  ],
  "edges": [
    {"source": "project:aenvo/muselink", "target": "tool:muse-connector", "relation": "README describes MuseLink as a desktop connector for Muse", "status": "source_claim", "evidence": "https://github.com/Aenvo/MuseLink/blob/4343545ef30f5939a88e0ff9ce7329227723336e/README.md"},
    {"source": "tool:muse-connector", "target": "service:muse", "relation": "README says Muse can access authorized devices through the connector", "status": "source_claim", "evidence": "https://github.com/Aenvo/MuseLink/blob/4343545ef30f5939a88e0ff9ce7329227723336e/README.md"},
    {"source": "project:aenvo/muselink", "target": "network:tailscale-funnel", "relation": "README lists Funnel as its default public HTTPS entry", "status": "source_claim", "evidence": "https://github.com/Aenvo/MuseLink/blob/4343545ef30f5939a88e0ff9ce7329227723336e/README.md"},
    {"source": "project:aenvo/muselink", "target": "security:windows-command-sandbox", "relation": "README describes an optional Windows sandbox and local approval flow", "status": "source_claim", "evidence": "https://github.com/Aenvo/MuseLink/blob/4343545ef30f5939a88e0ff9ce7329227723336e/README.md"}
  ]
}
~~~
