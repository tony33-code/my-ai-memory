---
type: github
status: processed
created: 2026-11-05
record_kind: knowledge_card
card_id: stackchan
subcategory: 桌面机器人
graph_include: true
summary: StackChan 是基于 M5Stack CoreS3 的开源桌面机器人项目，仓库包含设备固件、遥控端固件、手机应用与服务端代码。
key_points:
- 项目涉及舵机与机身机构；README 提醒不要在通电或状态未知时强行转动与电机相连的部件。
- 仓库代码和发布的硬件、固件、应用可能不同步，需核对板卡与版本。
- 本次未组装或运行设备，硬件兼容和实际动作未验证。
repositories:
- https://github.com/m5stack/StackChan
- https://github.com/m5stack/stackchan
archive_manifests:
- storage/repositories/m5stack/stackchan/versions/28b9f0c8bd6acd81cb3c70f1a93c3e373b39d400/manifest.json
discovery_urls:
- https://github.com/m5stack/StackChan
---

# StackChan：M5Stack 桌面机器人

## 项目要点

固定版本 README 将 StackChan 描述为基于 CoreS3（ESP32-S3）的桌面机器人项目。仓库包括设备固件、遥控器固件、移动端应用和服务端组件，覆盖机器人本体到控制界面的软件部分。

## 限制与安全

README 提醒，不要在电机通电或状态不确定时强行转动与电机相连的零件，以免损坏机构。仓库内容可能落后于已发布硬件、固件或应用；组装前应对照实际板卡版本、接线和当前固件说明。本次只读仓库文档和代码，未组装或驱动设备。该固定版本未找到仓库根目录 LICENSE 文件，因此这里不推断许可。

## 来源

- Repository: https://github.com/m5stack/StackChan
- Discovery URL: https://github.com/m5stack/StackChan
- Capture record: `robotics/2026-11-03-170843.md`
- Archived code: `storage/repositories/m5stack/stackchan/mirror.git`
- Commit: `28b9f0c8bd6acd81cb3c70f1a93c3e373b39d400`
- README: https://github.com/m5stack/StackChan/blob/28b9f0c8bd6acd81cb3c70f1a93c3e373b39d400/README.md
- Archive manifest: `storage/repositories/m5stack/stackchan/versions/28b9f0c8bd6acd81cb3c70f1a93c3e373b39d400/manifest.json`
- Checked: 2026-11-05; manifest reports a complete fixed-commit archive.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:m5stack/stackchan","label":"StackChan","type":"project"},{"id":"hardware:m5stack-cores3","label":"M5Stack CoreS3","type":"hardware"},{"id":"capability:desktop-robot","label":"桌面机器人","type":"capability"}],"edges":[{"source":"project:m5stack/stackchan","target":"hardware:m5stack-cores3","relation":"README 将 CoreS3 列为 StackChan 使用的主控板","status":"source_claim","evidence":"https://github.com/m5stack/StackChan/blob/28b9f0c8bd6acd81cb3c70f1a93c3e373b39d400/README.md"},{"source":"project:m5stack/stackchan","target":"capability:desktop-robot","relation":"README 描述包含舵机、设备固件和远程控制端的桌面机器人项目","status":"source_claim","evidence":"https://github.com/m5stack/StackChan/blob/28b9f0c8bd6acd81cb3c70f1a93c3e373b39d400/README.md"}]}
```
