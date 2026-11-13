---
type: github
status: processed
created: 2026-11-11
record_kind: knowledge_card
card_id: muse-video-prompts
subcategory: AI 视频与动画制作
graph_include: true
summary: apimodels.app 整理的 Muse 视频提示词库，提供分类浏览、单条提示词页面和 JSON 数据。
key_points:
- 固定版本 README 自述集合包含 2026-09-17 至 2026-11-04 发布的 204 条提示词，来自 68 位创作者。
- 204 条中 76 条提供全文，128 条只提供节选和 X 原帖链接。
- README 对 apimodels.app 的 Muse Video API 列出时长、画幅、提示词长度和参考图限制；部分对话式指令仅适用于 Muse 应用。
repositories:
- https://github.com/apimodels/muse-video-prompts
archive_manifests:
- storage/repositories/apimodels/muse-video-prompts/versions/0340f51357d56381b5ee958c0af3cb5bea695e37/manifest.json
discovery_urls:
- https://github.com/apimodels/muse-video-prompts
---

# Muse Video 提示词合集

## 项目结构

固定版本包含 `index.html`、`data/prompts.json` 和 `prompts/` 下的单条 Markdown 页面。已核对 204 个 Markdown 条目与 JSON 数组中的 204 条数据；README 将内容分为 13 类，包括多镜头卡点、男友 POV、自拍/Vlog、舞蹈、古风、动画 CG、长视频脚本和一句话指令。仓库页面和数据文件在此 commit 中存在；未运行网页验证交互行为。

README 将参考图拼贴、分镜时间点、人物与服装描述复用、Master/Clip 分段、舞蹈节拍标记，以及模拟手机拍摄瑕疵列为常见提示写法。这些是整理者从样本中归纳的写法，不是效果对比测试。

## 使用边界

README 称这些提示词由创作者在 Meta Muse 应用中使用后发布到 X，并说明只纳入明确表示使用 Muse 且帖子包含提示词的内容。该来源口径是项目整理者的陈述；本次没有逐条回查 204 个原帖，也没有独立重跑生成。

README 对 apimodels.app 的 Muse Video API 说明：每次请求 4–20 秒、仅 720p 横屏 16:9 或竖屏 9:16、提示词最多 4000 字；输入要么是 1 张首帧，要么是 1–4 张参考图，不能同时使用。依赖 Muse 在应用内打开链接、阅读帖子或定时执行的提示词不能直接由该 API 完成。这些是固定版本 README 对 apimodels.app 服务的说明，使用前应按其当前 API 文档核对。

## 许可

README 说明各条提示词的版权属于原作者；长提示词通常仅提供节选，完整文本需查看对应 X 原帖，商业使用前应核对原帖。README 将整理者撰写的写法说明、分类、标题、数据文件和浏览页标为 CC BY 4.0，并要求引用时注明 apimodels.app 和项目链接。许可说明不覆盖每条提示词的原作者权利。

## 相关卡片

- [Muse 参考图到长镜头先导片流程](muse-first-frame-trailer-workflow.md)：该卡片对应 README 中的 MV201，原帖链接为 https://x.com/jarvis11x/status/2113157755225669993。

## 来源

- Repository: https://github.com/apimodels/muse-video-prompts
- Discovery URL: https://github.com/apimodels/muse-video-prompts
- Capture record: tools/2026-11-10-151749.md
- Archived code: storage/repositories/apimodels/muse-video-prompts/
- Commit: 0340f51357d56381b5ee958c0af3cb5bea695e37
- Tree: 8c5dda1a7701822fa86181edefbe69cd8fe8f6d9
- README: [固定版本中文说明](https://github.com/apimodels/muse-video-prompts/blob/0340f51357d56381b5ee958c0af3cb5bea695e37/README.zh-CN.md)
- License: [LICENSE](https://github.com/apimodels/muse-video-prompts/blob/0340f51357d56381b5ee958c0af3cb5bea695e37/LICENSE)
- Manifest: storage/repositories/apimodels/muse-video-prompts/versions/0340f51357d56381b5ee958c0af3cb5bea695e37/manifest.json
- Checked: 2026-11-11; commit tree connectivity passed, 204 prompt Markdown files and 204 JSON entries verified, no submodules or LFS pointers; complete manifest saved.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:muse-video-prompts", "label": "Muse Video 提示词合集", "type": "project"},
    {"id": "dataset:muse-video-prompts", "label": "Muse 视频提示词数据集", "type": "dataset"},
    {"id": "tool:meta-muse-video", "label": "Meta Muse Video", "type": "tool"},
    {"id": "license:cc-by-4.0", "label": "CC BY 4.0", "type": "license"}
  ],
  "edges": [
    {"source": "project:muse-video-prompts", "target": "dataset:muse-video-prompts", "relation": "commit 包含 204 个提示词页面和 JSON 条目", "status": "verified", "evidence": "https://github.com/apimodels/muse-video-prompts/tree/0340f51357d56381b5ee958c0af3cb5bea695e37/prompts"},
    {"source": "dataset:muse-video-prompts", "target": "tool:meta-muse-video", "relation": "README 称集合条目是在 Meta Muse 应用中使用后发布的提示词", "status": "source_claim", "evidence": "https://github.com/apimodels/muse-video-prompts/blob/0340f51357d56381b5ee958c0af3cb5bea695e37/README.zh-CN.md"},
    {"source": "project:muse-video-prompts", "target": "license:cc-by-4.0", "relation": "README 将整理者撰写的说明、分类、标题、数据和浏览页标为 CC BY 4.0", "status": "source_claim", "evidence": "https://github.com/apimodels/muse-video-prompts/blob/0340f51357d56381b5ee958c0af3cb5bea695e37/README.zh-CN.md#出处版权与许可"}
  ]
}
```
