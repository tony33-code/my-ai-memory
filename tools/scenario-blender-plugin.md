---
type: x
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: scenario-blender-plugin
subcategory: 视觉设计与图片生成
graph_include: true
summary: "Scenario Labs 的 Blender 插件将在线生成服务接入 Blender。需要 Blender 5.0+、Scenario 账户、API 凭证和网络；生成会消耗 Creative Units，尚未本机验证。"
key_points:
- "提供图像、视频、3D、PBR 材质、音频和渲染等生成入口。"
- "许可为 GPL-3.0-or-later；插件开源不代表在线服务免费。"
- "X 帖对应的仓库为 scenario-labs/blender-plugin。"
repositories:
- https://github.com/scenario-labs/blender-plugin
archive_manifests:
- storage/repositories/scenario-labs/blender-plugin/versions/ee672620bfad3870b0a1ce3d52be74437a4608ab/manifest.json
discovery_urls:
- https://x.com/scenario_gg/status/2110705230539006235?s=12
---

# Scenario Blender Plugin

## 项目要点

Scenario Blender Plugin 把 Scenario 的生成服务接入 Blender，让创作者能在 3D 场景制作过程中调用图像、视频、模型、材质、音频和环境生成能力。使用者在 Blender 插件中选择生成类型、描述需求并调用账户额度，产物可继续放进场景编辑；服务需要账户、密钥和网络。

README 要求 Blender 5.0+、Scenario 账户、API key/secret 与互联网连接。列出的生成能力包括图像、视频、3D、PBR 材质、音频、渲染、blockout 和环境；生成消耗 Creative Units。项目声明 GPL-3.0-or-later。详见[固定 README](https://github.com/scenario-labs/blender-plugin/blob/ee672620bfad3870b0a1ce3d52be74437a4608ab/README.md)。

## 判断

插件把在线生成流程接入 Blender，但功能依赖账户、网络和点数。开源代码不等于免费或离线生成。

## 限制

未安装插件或连接服务；输出质量、点数消耗和服务价格未测试。该插件被标记为实验性。

## 来源

- Repository: https://github.com/scenario-labs/blender-plugin
- Discovery URL: https://x.com/scenario_gg/status/2110705230539006235?s=12
- Inbox record: tools/2026-10-16-210728.md
- Captured commit: ee672620bfad3870b0a1ce3d52be74437a4608ab
- README: https://github.com/scenario-labs/blender-plugin/blob/ee672620bfad3870b0a1ce3d52be74437a4608ab/README.md
- Archive manifest: storage/repositories/scenario-labs/blender-plugin/versions/ee672620bfad3870b0a1ce3d52be74437a4608ab/manifest.json
- Checked: 2026-10-19; manifest 标记 complete

## Knowledge Graph

```knowledge-graph
{
  "nodes":[
    {"id":"project:scenario-labs/blender-plugin","label":"Scenario Blender Plugin","type":"project"},
    {"id":"tool:blender","label":"Blender","type":"tool"},
    {"id":"service:scenario","label":"Scenario 在线生成服务","type":"service"}
  ],
  "edges":[
    {"source":"project:scenario-labs/blender-plugin","target":"tool:blender","relation":"作为 Blender 扩展运行","status":"source_claim","evidence":"https://github.com/scenario-labs/blender-plugin/blob/ee672620bfad3870b0a1ce3d52be74437a4608ab/README.md"},
    {"source":"project:scenario-labs/blender-plugin","target":"service:scenario","relation":"依赖在线账户与点数","status":"source_claim","evidence":"https://github.com/scenario-labs/blender-plugin/blob/ee672620bfad3870b0a1ce3d52be74437a4608ab/README.md"}
  ]
}
```
