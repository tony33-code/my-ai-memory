---
type: x
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: open-claude-ui
subcategory: 视觉设计与图片生成
graph_include: true
summary: Open Claude UI 是 React、TypeScript 与 Tailwind 的 Claude Design 风格组件项目。高保真和
  clean-room 为 README 自述；本机未验证，使用前需核对许可证、品牌和素材权利。
key_points:
- README 描述约 30 个组件模块及独立 CSS token 层。
- README 声明 MIT，并自述未使用专有二进制素材。
- 这是 UI/组件库，不是 Claude 客户端或模型 API。
repositories:
- https://github.com/Caho1/open-claude-ui
- https://github.com/caho1/open-claude-ui
archive_manifests:
- storage/repositories/caho1/open-claude-ui/versions/638800b8a4cee4513c8763c3df0ecf8a77b32379/manifest.json
discovery_urls:
- https://x.com/xulijian1994/status/2110590027453669498?s=12
---

# Open Claude UI

## Overview

React UI/组件项目。README 将其描述为 Claude Design 风格设计系统实现；不是 Claude 客户端，也不提供 Anthropic 模型 API。

## Source

- Repository: https://github.com/Caho1/open-claude-ui
- Discovery URL: https://x.com/xulijian1994/status/2110590027453669498?s=12
- Inbox record: tools/2026-10-16-013159.md
- Captured commit: 638800b8a4cee4513c8763c3df0ecf8a77b32379
- README: https://github.com/Caho1/open-claude-ui/blob/638800b8a4cee4513c8763c3df0ecf8a77b32379/README.md
- Archive manifest: storage/repositories/caho1/open-claude-ui/versions/638800b8a4cee4513c8763c3df0ecf8a77b32379/manifest.json
- Checked: 2026-10-19; manifest 标记 complete

## Repository Description

固定 README 自述包含约 30 个组件模块、React/TypeScript/Tailwind 技术栈和独立 CSS token 层，并称其为 clean-room recreation、未用专有二进制素材。以上未独立审计，详见[固定 README](https://github.com/Caho1/open-claude-ui/blob/638800b8a4cee4513c8763c3df0ecf8a77b32379/README.md)。README 声明 MIT；该声明不代替对商标、第三方素材和权利边界的审查。

## Analysis

可用于研究组件目录、token 和设计系统结构。所谓高保真和 clean-room 属项目自述，未作法律评估；产品使用前应审查品牌和素材权利。

## Unknowns and Limits

未安装依赖、构建或浏览器验证；组件与当前产品视觉的一致性未知。

## Knowledge Graph

```knowledge-graph
{
  "nodes":[
    {"id":"project:caho1/open-claude-ui","label":"Open Claude UI","type":"project"},
    {"id":"topic:design-systems","label":"设计系统","type":"topic"},
    {"id":"technology:css-design-tokens","label":"CSS 设计令牌","type":"technology"}
  ],
  "edges":[
    {"source":"project:caho1/open-claude-ui","target":"topic:design-systems","relation":"README 描述组件化设计系统实现","status":"source_claim","evidence":"https://github.com/Caho1/open-claude-ui/blob/638800b8a4cee4513c8763c3df0ecf8a77b32379/README.md"},
    {"source":"project:caho1/open-claude-ui","target":"technology:css-design-tokens","relation":"README 描述 CSS token 层","status":"source_claim","evidence":"https://github.com/Caho1/open-claude-ui/blob/638800b8a4cee4513c8763c3df0ecf8a77b32379/README.md"}
  ]
}
```
