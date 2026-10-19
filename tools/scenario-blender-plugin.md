---
type: x
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: scenario-blender-plugin
subcategory: 视觉设计与图片生成
graph_include: true
summary: Scenario Labs 的 Blender 插件将在线生成服务接入 Blender。README 标记为实验性，要求 Blender 5.0+、Scenario
  账户、API 凭证和联网，生成会消耗 Creative Units；未本机验证。
key_points:
- X 帖对应仓库核实为 scenario-labs/blender-plugin。
- README 列出图像、视频、3D、PBR、音频和渲染等能力。
- 项目为 GPL-3.0-or-later；开源插件不代表服务免费。
repositories:
- https://github.com/scenario-labs/blender-plugin
archive_manifests:
- storage/repositories/scenario-labs/blender-plugin/versions/ee672620bfad3870b0a1ce3d52be74437a4608ab/manifest.json
discovery_urls:
- https://x.com/scenario_gg/status/2110705230539006235?s=12
---

# Scenario Blender Plugin

## Overview

Scenario Labs 发布的实验性 Blender 扩展，用于在 Blender 中调用 Scenario 在线生成服务。X 帖链接对应仓库已核实为 scenario-labs/blender-plugin。

## Source

- Repository: https://github.com/scenario-labs/blender-plugin
- Discovery URL: https://x.com/scenario_gg/status/2110705230539006235?s=12
- Inbox record: tools/2026-10-16-210728.md
- Captured commit: ee672620bfad3870b0a1ce3d52be74437a4608ab
- README: https://github.com/scenario-labs/blender-plugin/blob/ee672620bfad3870b0a1ce3d52be74437a4608ab/README.md
- Archive manifest: storage/repositories/scenario-labs/blender-plugin/versions/ee672620bfad3870b0a1ce3d52be74437a4608ab/manifest.json
- Checked: 2026-10-19; manifest 标记 complete

## Repository Description

README 要求 Blender 5.0+、Scenario 账户、API key/secret 与互联网连接。列出的生成能力包括图像、视频、3D、PBR 材质、音频、渲染、blockout 和环境；生成消耗 Creative Units。README 声明 GPL-3.0-or-later。详见[固定 README](https://github.com/scenario-labs/blender-plugin/blob/ee672620bfad3870b0a1ce3d52be74437a4608ab/README.md)。

## Analysis

插件把在线生成流程接入 Blender，但功能依赖账户、网络和点数。开源代码不等于免费或离线生成。

## Unknowns and Limits

未安装插件或连接服务；输出质量、点数消耗和服务价格未测试。README 将项目标为实验性。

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
