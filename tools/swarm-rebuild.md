---
type: github
status: processed
created: 2026-11-06
record_kind: knowledge_card
card_id: swarm-rebuild
subcategory: 开发与设计参考
graph_include: true
summary: Swarm Rebuild 是一款 Chrome 扩展，用多指针动画重建网页的可视外观；它不复制页面功能，且代码复用许可未明确。
key_points:
- 扩展从当前页面生成 DOM 蓝图，再逐步重绘文本、形状、媒体与对齐参考线。
- 支持滚动跟随、播放速度、重播和回到真实页面；网页脚本不会在重绘层运行。
- README 说明原作 Swarm 没有许可，当前项目也尚未声明许可。
repositories:
- https://github.com/DhvanilPatel/swarm-cursors
- https://github.com/dhvanilpatel/swarm-cursors
archive_manifests:
- storage/repositories/dhvanilpatel/swarm-cursors/versions/e4746a5a99cea0031a30aa886350f2d4b1facc33/manifest.json
discovery_urls:
- https://github.com/DhvanilPatel/swarm-cursors
---

# Swarm Rebuild

## 项目要点

Chrome 扩展在用户触发后读取当前网页的可见结构与样式，覆盖原页面并用多指针动画重绘文字、形状、媒体、重复元素和参考线。用户可滚动驱动动画、调节速度、重播或退出回到真实页面。实现细节和使用方式见[固定版本 README](https://github.com/DhvanilPatel/swarm-cursors/blob/e4746a5a99cea0031a30aa886350f2d4b1facc33/README.md)。

## 限制与许可

这是视觉重建效果，不是可交互网页副本；扩展层中的网页脚本不会继续运行，部分跨域媒体、画布和长页面内容会以截图、占位或上限处理。README 称项目改编了未声明许可的 Swarm 网站，并明确当前仓库也尚未提供许可，因此再利用代码前需先核实权利。

## 来源

- Repository: https://github.com/DhvanilPatel/swarm-cursors
- Discovery URL: https://github.com/DhvanilPatel/swarm-cursors
- Capture record: `tools/2026-11-05-131922.md`
- Archived code: `storage/repositories/dhvanilpatel/swarm-cursors/mirror.git`
- Commit: `e4746a5a99cea0031a30aa886350f2d4b1facc33`
- README: https://github.com/DhvanilPatel/swarm-cursors/blob/e4746a5a99cea0031a30aa886350f2d4b1facc33/README.md
- Archive manifest: `storage/repositories/dhvanilpatel/swarm-cursors/versions/e4746a5a99cea0031a30aa886350f2d4b1facc33/manifest.json`
- Checked: 2026-11-06; archive manifest is complete with no warnings; not installed or run locally.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:dhvanilpatel/swarm-rebuild","label":"Swarm Rebuild","type":"project"},{"id":"capability:visual-webpage-reconstruction","label":"网页视觉重建动画","type":"capability"},{"id":"browser:chrome-extension","label":"Chrome 扩展","type":"software"}],"edges":[{"source":"project:dhvanilpatel/swarm-rebuild","target":"capability:visual-webpage-reconstruction","relation":"README 描述将当前网页重绘为多指针动画","status":"source_claim","evidence":"https://github.com/DhvanilPatel/swarm-cursors/blob/e4746a5a99cea0031a30aa886350f2d4b1facc33/README.md"},{"source":"project:dhvanilpatel/swarm-rebuild","target":"browser:chrome-extension","relation":"README 将项目作为 Chrome 扩展发布","status":"source_claim","evidence":"https://github.com/DhvanilPatel/swarm-cursors/blob/e4746a5a99cea0031a30aa886350f2d4b1facc33/README.md"}]}
```
