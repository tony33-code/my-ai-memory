---
type: github
status: processed
created: 2026-11-27
record_kind: knowledge_card
card_id: muse-gadget-sdk
subcategory: 开发与设计参考
graph_include: true
summary: Muse Gadgets 提供 ESP32、Linux 和实验性 Zephyr 设备 SDK 与固件，用于把自制设备接入 Muse。
key_points:
- 每台设备配对都需要 SDK token 和 Muse 手机应用。
- Linux 设备以安装账户权限执行命令和读写文件；账户有 sudo 权限时，Muse 也有。
- Zephyr 当前面向 Seeed XIAO nRF54L15 Sense，官方标注为实验性支持。
repositories:
- https://github.com/facebookincubator/muse-gadget-sdk
archive_manifests:
- storage/repositories/facebookincubator/muse-gadget-sdk/versions/a5f809f621c4cbdbd37336fe17e7cdb74cebf3fe/manifest.json
discovery_urls:
- https://github.com/facebookincubator/muse-gadget-sdk
---

# Muse Gadgets SDK

## 项目要点

该仓库提供 Muse Gadgets 的设备 SDK 与固件。ESP32 SDK 面向带屏幕、音频或传感器的自制设备；Linux SDK 可把 Raspberry Pi 或其他带 Bluetooth LE 的 Linux 设备接入 Muse；Zephyr SDK 提供面向 Seeed XIAO nRF54L15 Sense 的推按通话设备。仓库还包含 Muse Gadgets Test，可把手机摄像头或视频流送到 ESP32 屏幕。

## 使用条件与权限

- 配对每台设备都需要 Muse Gadgets SDK token 和 Muse 手机应用；ESP32 与 Linux 设备通过应用中的 Developer mode 添加。
- Linux 设备需要 Bluetooth LE、受支持的发行版、Python 3.9+、sudo 账户及 SDK token。命令执行和文件访问沿用安装账户权限；安装账户有 sudo 权限时，Muse 也能以该权限执行操作。
- Zephyr 文档将支持标为实验性，并注明 Muse 应用端仍有功能门控；当前说明面向 XIAO nRF54L15 Sense，移植到其他板卡需要自行适配。

## 许可与核对范围

仓库主体采用 Apache-2.0；README 列出多处第三方组件及各自的上游许可。此次只核对固定版本代码与文档，未构建固件、安装 Linux 服务或与 Muse 应用配对。

## 来源

- Repository: https://github.com/facebookincubator/muse-gadget-sdk
- Discovery URL: https://github.com/facebookincubator/muse-gadget-sdk
- Capture record: `tools/2026-11-26-231745.md`
- Archived code: `storage/repositories/facebookincubator/muse-gadget-sdk/`
- Commit: `a5f809f621c4cbdbd37336fe17e7cdb74cebf3fe`
- Checked: 2026-11-27

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:muse-gadget-sdk", "label": "Muse Gadgets SDK", "type": "project"},
    {"id": "platform:esp32", "label": "ESP32", "type": "platform"},
    {"id": "platform:linux", "label": "Linux", "type": "platform"},
    {"id": "platform:zephyr", "label": "Zephyr", "type": "platform"},
    {"id": "app:muse", "label": "Muse app", "type": "application"}
  ],
  "edges": [
    {"source": "project:muse-gadget-sdk", "target": "platform:esp32", "relation": "提供用于连接 Muse 的 ESP32 设备 SDK 与固件", "status": "source_claim", "evidence": "https://github.com/facebookincubator/muse-gadget-sdk/blob/a5f809f621c4cbdbd37336fe17e7cdb74cebf3fe/README.md"},
    {"source": "project:muse-gadget-sdk", "target": "platform:linux", "relation": "提供 Linux Device SDK，并以安装账户权限运行设备命令", "status": "source_claim", "evidence": "https://github.com/facebookincubator/muse-gadget-sdk/blob/a5f809f621c4cbdbd37336fe17e7cdb74cebf3fe/linux/README.md"},
    {"source": "project:muse-gadget-sdk", "target": "platform:zephyr", "relation": "提供面向 XIAO nRF54L15 Sense 的实验性推按通话固件", "status": "source_claim", "evidence": "https://github.com/facebookincubator/muse-gadget-sdk/blob/a5f809f621c4cbdbd37336fe17e7cdb74cebf3fe/zephyr/README.md"},
    {"source": "project:muse-gadget-sdk", "target": "app:muse", "relation": "设备通过 Muse 手机应用完成配对并接入 Muse", "status": "source_claim", "evidence": "https://github.com/facebookincubator/muse-gadget-sdk/blob/a5f809f621c4cbdbd37336fe17e7cdb74cebf3fe/README.md"}
  ]
}
```
