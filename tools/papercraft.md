---
type: github
status: processed
created: 2026-12-01
record_kind: knowledge_card
card_id: papercraft
subcategory: AI 游戏与互动创作
graph_include: true
summary: 面向 Agent Skills 的纸艺创作工具包，可制作弹出式纸艺场景、互动内容、网页、动画与视频。
key_points:
- 提供 2D Canvas 与 3D Three.js 模板，以及纸片、折页、铰链、光影、运动和声音组件。
- capture.py 可按不同画幅输出静帧和视频；检查脚本用于画面测量与构建报告。
- 图像生成是可选步骤；题材和画面设计由用户简报与参考资料决定。
repositories:
- https://github.com/xikhar/papercraft
archive_manifests:
- storage/repositories/xikhar/papercraft/versions/30e9aaff8aa244e2237f3ea8921952dcd2e8cda8/manifest.json
discovery_urls:
- https://github.com/xikhar/papercraft
---

# Papercraft：弹出式纸艺 Agent Skill

## 项目要点

Papercraft 将一种手工弹出式纸艺风格整理为 Agent Skill 和浏览器开发工具包。主体由印刷纸片、折叠结构、铰链运动、分层阴影和微距景深构成；同一套方法可用于游戏、交互场景、网页、动画和视频。

仓库提供 2D Canvas 与 3D Three.js 模板，配有纸片材质、折叠结构、角色行走、动画、环境效果和声音组件。使用者替换场景内容并沿用模板框架。README 和 Skill 指南建议先用测试卡确认材质与光影，再定时捕获画面、运行测量并按画面结果修正。

安装命令为 npx skills add xikhar/papercraft。Skill 指南把内置示例定位为实现参考；它要求新项目按用户的题材重新设计元素，不直接复制示例内容。图像生成仅在用户要求时使用。

## 限制

- 模板面向现代浏览器，Three.js 从 CDN 加载；捕获脚本需要 Python 3、NumPy、Pillow 与 Playwright/Chrome，视频输出还需要 ffmpeg。
- 本次检查了固定版本文档和归档文件，未安装 Skill、运行模板或验证导出结果。

## 来源

- Repository: https://github.com/xikhar/papercraft
- Discovery URL: https://github.com/xikhar/papercraft
- Capture record: tools/2026-11-30-113438.md
- Archived code: storage/repositories/xikhar/papercraft/mirror.git
- Captured commit: 30e9aaff8aa244e2237f3ea8921952dcd2e8cda8
- README: https://github.com/xikhar/papercraft/blob/30e9aaff8aa244e2237f3ea8921952dcd2e8cda8/README.md
- Skill guide: https://github.com/xikhar/papercraft/blob/30e9aaff8aa244e2237f3ea8921952dcd2e8cda8/skills/papercraft/SKILL.md
- Checked: 2026-12-01; manifest complete, no warnings or submodules, no Git LFS pointer files
- License: MIT

## Knowledge Graph

~~~knowledge-graph
{
  "nodes": [
    {"id": "project:xikhar/papercraft", "label": "Papercraft", "type": "project"},
    {"id": "skill:papercraft", "label": "Papercraft Agent Skill", "type": "agent_skill"},
    {"id": "style:pop-up-papercraft", "label": "弹出式纸艺风格", "type": "visual_style"},
    {"id": "runtime:browser-canvas-threejs", "label": "浏览器 Canvas 与 Three.js", "type": "runtime"},
    {"id": "tool:papercraft-capture", "label": "capture.py", "type": "tool"}
  ],
  "edges": [
    {"source": "project:xikhar/papercraft", "target": "skill:papercraft", "relation": "仓库提供面向 Agent 的纸艺创作 Skill", "status": "source_claim", "evidence": "https://github.com/xikhar/papercraft/blob/30e9aaff8aa244e2237f3ea8921952dcd2e8cda8/README.md"},
    {"source": "skill:papercraft", "target": "style:pop-up-papercraft", "relation": "Skill 将弹出式纸艺定义为创作目标", "status": "source_claim", "evidence": "https://github.com/xikhar/papercraft/blob/30e9aaff8aa244e2237f3ea8921952dcd2e8cda8/skills/papercraft/SKILL.md"},
    {"source": "project:xikhar/papercraft", "target": "runtime:browser-canvas-threejs", "relation": "README 提供 Canvas 与 Three.js 浏览器模板", "status": "source_claim", "evidence": "https://github.com/xikhar/papercraft/blob/30e9aaff8aa244e2237f3ea8921952dcd2e8cda8/README.md"},
    {"source": "project:xikhar/papercraft", "target": "tool:papercraft-capture", "relation": "README 将 capture.py 用于多画幅静帧和视频导出", "status": "source_claim", "evidence": "https://github.com/xikhar/papercraft/blob/30e9aaff8aa244e2237f3ea8921952dcd2e8cda8/README.md"}
  ]
}
~~~
