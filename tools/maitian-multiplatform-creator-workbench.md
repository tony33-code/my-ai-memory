---
type: github
status: processed
created: 2026-11-19
record_kind: knowledge_card
card_id: maitian-multiplatform-creator-workbench
subcategory: 内容运营与创作者工具
graph_include: true
summary: 麦田为多平台创作者提供发布排程、浏览器自动填写、流量统计和可选转化分析工作台。
key_points:
- 主安装路径面向常开 Mac，需 Node.js 22.5+ 和 Chrome；Windows 安装器为社区贡献，开机自启尚未适配。
- 发布助手 Chrome 扩展负责平台适配；B站、抖音、小红书、视频号只填表并等待用户最终发布。
- 项目声明 MIT；功能和平台行为来自仓库说明，本次未安装或验证真实平台账号流程。
repositories:
- https://github.com/CzzzzzzJ/mdldm-maitian
- https://github.com/czzzzzzj/mdldm-maitian
archive_manifests:
- storage/repositories/czzzzzzj/mdldm-maitian/versions/575e2998b9667ae2c61b175d6e8e17f94b3c7621/manifest.json
discovery_urls:
- https://github.com/CzzzzzzJ/mdldm-maitian
---

# 麦田多平台创作者工作台

## 项目要点

麦田把多平台视频分发、排程、发布状态、播放互动数据和复盘集中到一台常开的电脑。Node.js 服务使用专用 Chrome 与发布助手扩展填写平台后台；X、YouTube、Instagram 和自有站点可按配置自动提交，B站、抖音、小红书、视频号则填好后由用户确认发布。工作台还会汇总粉丝和作品指标；接入自有站点后可按期次统计注册与收入。以上为固定版本 README 的项目说明。

仓库包含 Claude Code/Codex 发布 Skill 和 Chrome 发布助手扩展；扩展需安装在麦田专用 Chrome。README 声明不会保存平台密码，并建议使用自己的已登录浏览器。项目声明 [MIT 许可证](https://github.com/CzzzzzzJ/mdldm-maitian/blob/575e2998b9667ae2c61b175d6e8e17f94b3c7621/LICENSE)。

## 限制

README 的主安装路径要求 macOS、Node.js 22.5+ 和 Google Chrome。仓库另提供 Windows 社区安装脚本，但注明开机自启尚未适配。小红书采用低频浏览器交互；国内平台的最终发布需要用户操作。本次未安装项目或登录平台验证采集、排程和发布效果。

## 来源

- Repository: https://github.com/CzzzzzzJ/mdldm-maitian
- Discovery URL: https://github.com/CzzzzzzJ/mdldm-maitian
- Capture record: `tools/2026-11-18-123912.md`
- Archived code: `storage/repositories/czzzzzzj/mdldm-maitian/`
- Commit: `575e2998b9667ae2c61b175d6e8e17f94b3c7621`
- Archive manifest: `storage/repositories/czzzzzzj/mdldm-maitian/versions/575e2998b9667ae2c61b175d6e8e17f94b3c7621/manifest.json`
- Checked: 2026-11-19; README, install sections and license checked

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:czzzzzzj/mdldm-maitian", "label": "麦田", "type": "project"},
    {"id": "tool:maitian-publish-assistant", "label": "麦田发布助手", "type": "tool"},
    {"id": "platform:creator-backends", "label": "创作者平台后台", "type": "platform"}
  ],
  "edges": [
    {"source": "project:czzzzzzj/mdldm-maitian", "target": "tool:maitian-publish-assistant", "relation": "通过 Chrome 扩展填写和调度平台发布流程", "status": "source_claim", "evidence": "https://github.com/CzzzzzzJ/mdldm-maitian/blob/575e2998b9667ae2c61b175d6e8e17f94b3c7621/README.md"},
    {"source": "project:czzzzzzj/mdldm-maitian", "target": "platform:creator-backends", "relation": "从已登录的创作者后台读取作品和粉丝指标", "status": "source_claim", "evidence": "https://github.com/CzzzzzzJ/mdldm-maitian/blob/575e2998b9667ae2c61b175d6e8e17f94b3c7621/README.md"}
  ]
}
```


## Capture Provenance

- `tools/2026-11-18-124054.md`
