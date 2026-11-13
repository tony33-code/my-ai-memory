---
type: github
status: processed
created: 2026-11-03
record_kind: knowledge_card
card_id: gathered-scenes-zine-skill
subcategory: 视觉设计与图片生成
graph_include: true
summary: Gathered Scenes Zine 提供两个 Codex 生图 Skill：一个保留原照片作为拼贴锚点，另一个只借用照片语义并重新创作。
key_points:
- 实景拼贴保留照片中的真实场景关系；影像蒸馏不把原照片放入最终作品。
- 两条路径分别对应不同调用 Skill，适合照片事实保留与独立插画表达。
- 仓库 LICENSE 限个人非商业使用；商业或付费使用需事先取得书面许可。
repositories:
- https://github.com/Zeejay0/gathered-scenes-zine-skill
- https://github.com/zeejay0/gathered-scenes-zine-skill
archive_manifests:
- storage/repositories/zeejay0/gathered-scenes-zine-skill/versions/b9edb836c9dd5c5d80995e89ebcaba34b75fd58f/manifest.json
discovery_urls:
- https://github.com/Zeejay0/gathered-scenes-zine-skill
---

# Gathered Scenes Zine：照片拼贴与场景蒸馏 Skills

## 项目要点

Gathered Scenes Zine 是一组围绕照片创作拼贴插画的 Codex Skills，提供两种不同处理方式：实景拼贴保留原照片中的人物、物件和空间关系，再用色块、纸张边界与抽象形状延展画面；影像蒸馏则先提取照片的主题、情绪和隐喻，再生成不含原照片的独立插画。仓库还提供观察记录和案例档案，帮助组织创作输入与视觉方向。[README](https://github.com/Zeejay0/gathered-scenes-zine-skill/blob/b9edb836c9dd5c5d80995e89ebcaba34b75fd58f/README.md)

使用时选择一张照片和希望保留的内容，调用对应 Skill 描述构图或情绪，生成拼贴或新插画；两条路线的选择取决于成品是否需要出现原照片。

## 限制

- LICENSE 仅允许个人学习、实验、研究或爱好等非商业使用；面向组织或带来商业利益的使用不属于该许可范围，商业使用需事先书面许可。
- README 描述的是 Skill 设计与作者案例；本机未运行 Codex 图像生成流程，未独立比较生成结果。
- 仓库中的品牌与服务宣传不构成这两个 Skill 的功能验证。

## 来源

- Repository: https://github.com/Zeejay0/gathered-scenes-zine-skill
- Discovery URL: https://github.com/Zeejay0/gathered-scenes-zine-skill
- Capture record: tools/2026-11-03-113652-github-gathered-scenes-zine-skill.md
- Archived code: storage/repositories/zeejay0/gathered-scenes-zine-skill/
- Commit: b9edb836c9dd5c5d80995e89ebcaba34b75fd58f
- README: https://github.com/Zeejay0/gathered-scenes-zine-skill/blob/b9edb836c9dd5c5d80995e89ebcaba34b75fd58f/README.md
- License: https://github.com/Zeejay0/gathered-scenes-zine-skill/blob/b9edb836c9dd5c5d80995e89ebcaba34b75fd58f/LICENSE
- Archive manifest: storage/repositories/zeejay0/gathered-scenes-zine-skill/versions/b9edb836c9dd5c5d80995e89ebcaba34b75fd58f/manifest.json
- Checked: 2026-11-03; manifest reports complete. The fixed-commit README and custom license were read from the local archive.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:zeejay0/gathered-scenes-zine-skill", "label": "Gathered Scenes Zine", "type": "project"},
    {"id": "skill:real-scene-collage", "label": "实景拼贴 Skill", "type": "skill"},
    {"id": "skill:scene-distillation", "label": "影像蒸馏 Skill", "type": "skill"},
    {"id": "license:personal-noncommercial", "label": "Personal Non-Commercial License", "type": "license"}
  ],
  "edges": [
    {"source": "project:zeejay0/gathered-scenes-zine-skill", "target": "skill:real-scene-collage", "relation": "README says the source photo remains a visual anchor", "status": "source_claim", "evidence": "https://github.com/Zeejay0/gathered-scenes-zine-skill/blob/b9edb836c9dd5c5d80995e89ebcaba34b75fd58f/README.md"},
    {"source": "project:zeejay0/gathered-scenes-zine-skill", "target": "skill:scene-distillation", "relation": "README says the source photo is used semantically but omitted from the result", "status": "source_claim", "evidence": "https://github.com/Zeejay0/gathered-scenes-zine-skill/blob/b9edb836c9dd5c5d80995e89ebcaba34b75fd58f/README.md"},
    {"source": "project:zeejay0/gathered-scenes-zine-skill", "target": "license:personal-noncommercial", "relation": "Repository LICENSE limits use to personal non-commercial purposes", "status": "source_claim", "evidence": "https://github.com/Zeejay0/gathered-scenes-zine-skill/blob/b9edb836c9dd5c5d80995e89ebcaba34b75fd58f/LICENSE"}
  ]
}
```
