---
type: github
status: processed
created: 2026-11-05
record_kind: knowledge_card
card_id: open-source-hands
subcategory: AI 游戏与互动创作
graph_include: true
summary: open-source-hands 是基于 MediaPipe Hands 与 three.js 的浏览器手势库和游戏起始项目，提供姿势、动作和双手手势识别。
key_points:
- README 列出 20 种姿势、16 种动作和 5 种双手手势；这些覆盖范围未由本次复测。
- 仓库含合成手部测试；摄像头权限需要 HTTPS 或 localhost。
- README 声称视频在本地处理，项目声明 MIT。
repositories:
- https://github.com/abouchedidxcode/open-source-hands
archive_manifests:
- storage/repositories/abouchedidxcode/open-source-hands/versions/dd79fb7b3a9d2e9868e433611e6b8737dfca3936/manifest.json
discovery_urls:
- https://github.com/abouchedidxcode/open-source-hands
---

# Open Source Hands：浏览器手势交互库

## 项目要点

固定版本 README 将其描述为依赖 MediaPipe Hand Landmarker 的 TypeScript 手势库和 three.js 游戏起始项目。流程以 21 个手部关键点构建姿势、动作和双手手势；README 列出 20 种姿势、16 种动作和 5 种双手手势，并提供配套游戏示例及调试工具。

## 限制

浏览器摄像头访问需要 HTTPS 或 localhost。README 声称手部视频在本地处理；本次未运行浏览器或检查网络流量。仓库含合成手部数据测试，但它们不等同于真实摄像头、不同光照和用户动作下的准确率验证。

## 许可

仓库声明 MIT 许可。

## 来源

- Repository: https://github.com/abouchedidxcode/open-source-hands
- Discovery URL: https://github.com/abouchedidxcode/open-source-hands
- Capture record: `tools/2026-11-04-091118.md`
- Archived code: `storage/repositories/abouchedidxcode/open-source-hands/mirror.git`
- Commit: `dd79fb7b3a9d2e9868e433611e6b8737dfca3936`
- README: https://github.com/abouchedidxcode/open-source-hands/blob/dd79fb7b3a9d2e9868e433611e6b8737dfca3936/README.md
- Archive manifest: `storage/repositories/abouchedidxcode/open-source-hands/versions/dd79fb7b3a9d2e9868e433611e6b8737dfca3936/manifest.json`
- Checked: 2026-11-05; manifest reports a complete fixed-commit archive.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:abouchedidxcode/open-source-hands","label":"Open Source Hands","type":"project"},{"id":"dependency:mediapipe-hand-landmarker","label":"MediaPipe Hand Landmarker","type":"dependency"},{"id":"capability:browser-hand-gestures","label":"浏览器手势识别","type":"capability"}],"edges":[{"source":"project:abouchedidxcode/open-source-hands","target":"dependency:mediapipe-hand-landmarker","relation":"README 描述使用 MediaPipe Hand Landmarker 输出 21 个手部关键点","status":"source_claim","evidence":"https://github.com/abouchedidxcode/open-source-hands/blob/dd79fb7b3a9d2e9868e433611e6b8737dfca3936/README.md"},{"source":"project:abouchedidxcode/open-source-hands","target":"capability:browser-hand-gestures","relation":"README 列出姿势、动作和双手手势识别及 three.js 示例","status":"source_claim","evidence":"https://github.com/abouchedidxcode/open-source-hands/blob/dd79fb7b3a9d2e9868e433611e6b8737dfca3936/README.md"}]}
```
