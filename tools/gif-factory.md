---
type: github
status: processed
created: 2026-11-09
record_kind: knowledge_card
card_id: gif-factory
subcategory: AI 视频与动画制作
graph_include: true
summary: GIF 工厂是一组面向 Codex 的图像生成与动画制作工作流，按参考图和风格产出 GIF、动态海报、动态绘本等内容；示例与许可范围需分别核验。
key_points:
- 项目 README 列出 6 类 GIF、9 个风格入口和 56 个动态案例；这些数量与样例是仓库自述。
- 导出 GIF 的工作流要求能生成图片并运行脚本；仓库指南使用 Python 3 与 Pillow，部分 MP4 预览需 FFmpeg。
- MIT 仅覆盖制作脚本和 Skill 文档，不授予案例角色、参考设计、网络照片、第三方插画、字体或音乐的额外权利。
repositories:
- https://github.com/WoYun520/gif-factory
- https://github.com/woyun520/gif-factory
archive_manifests:
- storage/repositories/woyun520/gif-factory/versions/a4e2d6d853c91e9ec25d77c7819b3f09e0a11385/manifest.json
discovery_urls:
- https://github.com/WoYun520/gif-factory
---

# GIF 工厂：参考图驱动的 GIF 与动态视觉制作 Skill

## 项目要点

仓库提供面向 Codex 的图像和动画制作指南、脚本、风格说明与案例。使用方式是提供参考图、选择风格并描述动作；README 给出的调用名为 `$pixel-gif-sticker-pack`。项目列出像素、人物与宠物、材质吉祥物、光栅卡、动态海报等 GIF 方向，并扩展到动态绘本和品牌短片。[固定版本 README](https://github.com/WoYun520/gif-factory/blob/a4e2d6d853c91e9ec25d77c7819b3f09e0a11385/README.md)

仓库说明 GIF 导出脚本使用 Python 3 和 Pillow；MP4 预览需要 FFmpeg。是否能在具体环境中工作取决于可用的图像生成工具、脚本运行环境、字体和所选工作流。[制作指南（固定 commit）](https://github.com/WoYun520/gif-factory/blob/a4e2d6d853c91e9ec25d77c7819b3f09e0a11385/GUIDE.md) [Skill（固定 commit）](https://github.com/WoYun520/gif-factory/blob/a4e2d6d853c91e9ec25d77c7819b3f09e0a11385/SKILL.md)

## 限制与许可

README 提醒，风格入口不代表所有素材和动作都已验证；每次产出仍需检查实际 GIF、数量、循环时长和画面。仓库案例与功能清单是项目方展示，未在本次任务中安装 Skill、生成 GIF 或独立复核案例结果。

仓库声明制作脚本和 Skill 文档采用 MIT 许可，但明确不将动态海报中的角色与参考设计语言、光栅卡案例中的角色 IP/网络照片/他人插画一并授权。第三方配乐和字体按各自许可使用；不能仅凭代码仓库的 MIT 声明推断案例素材可商用。[固定版本 README 的许可说明](https://github.com/WoYun520/gif-factory/blob/a4e2d6d853c91e9ec25d77c7819b3f09e0a11385/README.md)

## 来源

- Repository: https://github.com/WoYun520/gif-factory
- Discovery URL: https://github.com/WoYun520/gif-factory
- Capture record: `tools/2026-11-08-173142.md`
- Archived code: `storage/repositories/woyun520/gif-factory/mirror.git`
- Commit: `a4e2d6d853c91e9ec25d77c7819b3f09e0a11385`
- README: https://github.com/WoYun520/gif-factory/blob/a4e2d6d853c91e9ec25d77c7819b3f09e0a11385/README.md
- Archive manifest: `storage/repositories/woyun520/gif-factory/versions/a4e2d6d853c91e9ec25d77c7819b3f09e0a11385/manifest.json`
- Checked: 2026-11-09; manifest reports a complete fixed-commit shallow archive with no submodules or LFS objects.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id":"project:woyun520/gif-factory","label":"GIF 工厂","type":"project"},
    {"id":"capability:reference-driven-gif-workflows","label":"参考图驱动的 GIF 工作流","type":"capability"},
    {"id":"license:gif-factory-mit-scope","label":"MIT 许可范围与案例素材权利边界","type":"concept"}
  ],
  "edges": [
    {"source":"project:woyun520/gif-factory","target":"capability:reference-driven-gif-workflows","relation":"README 描述按参考图与所选风格制作 GIF、海报和动态内容","status":"source_claim","evidence":"https://github.com/WoYun520/gif-factory/blob/a4e2d6d853c91e9ec25d77c7819b3f09e0a11385/README.md"},
    {"source":"project:woyun520/gif-factory","target":"license:gif-factory-mit-scope","relation":"README 将 MIT 限定于制作脚本与 Skill 文档，并排除部分案例素材权利","status":"source_claim","evidence":"https://github.com/WoYun520/gif-factory/blob/a4e2d6d853c91e9ec25d77c7819b3f09e0a11385/README.md"}
  ]
}
```
