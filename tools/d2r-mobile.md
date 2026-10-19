---
type: github
status: processed
created: 2026-10-15
---

# D2R Mobile：Diablo II Resurrected 的 iOS/macOS 移植层

## Overview

仓库 README 描述一个为自有 Nintendo Switch 游戏文件构建的 iOS/macOS 兼容层：对少量平台指令做重写、将图形/着色器适配到 Metal、提供宿主系统服务和触屏界面；游戏文件不随项目提供。README 列出 iOS/iPadOS、Apple silicon Mac 的设备/系统要求，属于上游自述。

## Category

软件与开发工具

## Source

- Project: https://github.com/d2r-mobile/d2r-mobile
- Release reviewed: https://github.com/d2r-mobile/d2r-mobile/releases/tag/v1.0.1
- Capture record: `tools/2026-10-15-002320-github-d2r-mobile-releases.md`
- Reviewed: 2026-10-15; repository README and available project/license documentation.

## Technology

- 主要为 C，代码与安装流程围绕 iOS/macOS、Metal、签名/侧载和 Switch 游戏文件；仓库 LICENSE 为 MIT。用户需自行提供游戏文件并按平台要求构建/签名。

## Architecture

- README 的流程将程序重写、系统服务兼容层、原图形 API 到 Metal 的转换、iOS app shell 分开；也提供 coding-agent skill 自动准备、构建、签名和安装。

## Relation To My Research

- 是 Agent 辅助大型兼容层/移植任务的案例，值得跟踪其人工确认、文件准备和构建验证边界；与机器人和个人 Inbox 的直接业务关系较低。

## Evaluation

中高。GitHub Releases 当前显示最新为 v1.0.1（2026-10-13），发布说明称修复 v1.0 shell 无法完成打包的问题。设备性能、兼容范围和“60 fps/续航”等为项目自述；本次未下载或运行。必须先核对源文件和设备要求。

## Next Action

- [ ] 阅读 README、docs/NO_XCODE.md 与 v1.0.1 release notes；确认设备、系统、合法自有游戏文件与签名路径后再判断是否试用。
