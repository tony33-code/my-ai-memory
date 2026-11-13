---
type: x
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: open-claude-ui
subcategory: 视觉设计与图片生成
graph_include: true
summary: "Open Claude UI 是 React、TypeScript 与 Tailwind 的 Claude Design 风格组件项目，可作为界面开发参考；本机未验证，使用前需核对许可证、品牌和素材权利。"
key_points:
- "包含约 30 个组件模块和独立 CSS token 层。"
- "项目声明 MIT，并称未使用专有二进制素材；声明未独立审计。"
- "这是 UI/组件库，不是 Claude 客户端或模型 API。"
repositories:
- https://github.com/Caho1/open-claude-ui
- https://github.com/caho1/open-claude-ui
archive_manifests:
- storage/repositories/caho1/open-claude-ui/versions/638800b8a4cee4513c8763c3df0ecf8a77b32379/manifest.json
discovery_urls:
- https://x.com/xulijian1994/status/2110590027453669498?s=12
---

# Open Claude UI

## 项目要点

Open Claude UI 是一个用于研究和复刻 Claude 风格界面的前端项目，提供 React/TypeScript 组件与样式层，适合检查界面布局或作为界面原型参考。它是界面实现素材，不代表 Claude 官方应用或模型服务；实际接入后端与功能需另行确认。

项目约有 30 个组件模块、React/TypeScript/Tailwind 技术栈和独立 CSS token 层，并称其为 clean-room recreation、未用专有二进制素材。以上未独立审计，详见[固定 README](https://github.com/Caho1/open-claude-ui/blob/638800b8a4cee4513c8763c3df0ecf8a77b32379/README.md)。项目声明 MIT；该声明不代替对商标、第三方素材和权利边界的审查。

## 判断

可用于研究组件目录、token 和设计系统结构。所谓高保真和 clean-room 属项目自述，未作法律评估；产品使用前应审查品牌和素材权利。

## 限制

未安装依赖、构建或浏览器验证；组件与当前产品视觉的一致性未知。

## 来源

- Repository: https://github.com/Caho1/open-claude-ui
- Discovery URL: https://x.com/xulijian1994/status/2110590027453669498?s=12
- Inbox record: tools/2026-10-16-013159.md
- Captured commit: 638800b8a4cee4513c8763c3df0ecf8a77b32379
- README: https://github.com/Caho1/open-claude-ui/blob/638800b8a4cee4513c8763c3df0ecf8a77b32379/README.md
- Archive manifest: storage/repositories/caho1/open-claude-ui/versions/638800b8a4cee4513c8763c3df0ecf8a77b32379/manifest.json
- Checked: 2026-10-19; manifest 标记 complete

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
