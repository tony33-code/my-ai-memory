---
type: github
status: processed
created: 2026-10-10
record_kind: knowledge_card
card_id: cy-carousel-skill
subcategory: "内容运营与创作者工具"
graph_include: true
summary: "cy-carousel 是面向 Claude Code 和 Codex 的图文轮播制作 Skill，覆盖事实核查、素材许可记录、排版、渲染和检查。打包不会自动发布，本机未运行。"
key_points:
- "标准输出为封面加 10 页、1440×1920 轮播，并附来源清单。"
- "根目录 LICENSE 为 MIT；随附字体按 SIL OFL 1.1 分发。"
- "归档未发现子模块或完整性警告；跨平台行为和输出效果未验证。"
repositories:
  - https://github.com/chengyi-ai/cy-carousel-skill
archive_manifests:
  - storage/repositories/chengyi-ai/cy-carousel-skill/versions/5aa367f76499475fa9bba68f255e6da848a1d226/manifest.json
discovery_urls:
  - https://github.com/chengyi-ai/cy-carousel-skill
---

# cy-carousel：可核查的图文轮播制作 Skill

## 项目要点

cy-carousel 是制作可核查图文轮播的 Skill，重点不只是排版，还把选题比较、事实核查、素材来源与许可记录、渲染检查和打包纳入一条流程。输入是主题、参考资料和图片，产物是可审阅、可发布的轮播文件包；最后发布仍由使用者完成。

流程包括比较候选选题、回到论文或一手史料核对事实、记录素材来源与许可、手工排版、渲染、自动检查和打包。仓库提供相应脚本；打包后不会自动发布。

README 所列环境为 Python 3.10+、Pillow 12.1+、numpy 2+ 和 PyMuPDF。扫描书页找词依赖 macOS Vision；项目称论文页面矢量渲染可跨平台。样例目录提供预览、文案和部分制作脚本，但不包含原始图片、论文 PDF 和事实表。

## 核实结果

- 固定 commit 根目录包含 `LICENSE`，其文本为 MIT；README 和归档内字体说明称随附字体受 SIL Open Font License 1.1 约束，不属于 MIT 范围。
- 项目的自动检查覆盖文字出界和若干版式红线；事实正确性、素材授权判断和最终视觉效果仍依赖人工审阅，未由本次运行验证。

## 判断

它把来源回查、素材许可记录和版式检查放进内容生产流程，适合作为 AI 辅助图文创作的工作模板。项目介绍了检查机制，但不能据此认定内容事实或素材权利已自动核实。

## 限制

- 未安装或运行 Skill；不同操作系统上的完整制作流程尚未实测。
- 项目的质量控制和样例效果为项目自述，未独立评估检查覆盖率。
- 字体许可与示例素材许可需按各自随附文件和成品记录分别确认；示例原始素材未完整包含在仓库中。

## 相关项目

- 可作为知识内容制作、来源追溯及素材许可管理的参考工具。

## 来源

- Repository: https://github.com/chengyi-ai/cy-carousel-skill
- Discovery URL: https://github.com/chengyi-ai/cy-carousel-skill
- Capture record: `tools/2026-10-10-014200-github-chengyi-ai-cy-carousel-skill.md`
- Archived code: `storage/repositories/chengyi-ai/cy-carousel-skill/mirror.git`
- Captured commit: `5aa367f76499475fa9bba68f255e6da848a1d226`
- README: https://github.com/chengyi-ai/cy-carousel-skill/blob/5aa367f76499475fa9bba68f255e6da848a1d226/README.md
- License: https://github.com/chengyi-ai/cy-carousel-skill/blob/5aa367f76499475fa9bba68f255e6da848a1d226/LICENSE
- Archive manifest: `storage/repositories/chengyi-ai/cy-carousel-skill/versions/5aa367f76499475fa9bba68f255e6da848a1d226/manifest.json`
- Checked: 2026-10-20; manifest reports complete, with no warnings or submodules. Mirror size is 59,117,394 bytes and history contains 37 commits; below the 100,000,000-byte threshold, history is retained.
- Access: fixed-commit README, license and code mirror are available; no installation or runtime validation was performed.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:chengyi-ai/cy-carousel-skill", "label": "cy-carousel", "type": "project"},
    {"id": "concept:carousel-content-production", "label": "图文轮播内容制作", "type": "concept"},
    {"id": "feature:source-and-license-tracking", "label": "来源与素材许可记录", "type": "feature"},
    {"id": "feature:carousel-layout-checks", "label": "轮播排版与自动检查", "type": "feature"},
    {"id": "license:mit-and-ofl", "label": "MIT 与 SIL OFL 1.1", "type": "license"}
  ],
  "edges": [
    {"source": "project:chengyi-ai/cy-carousel-skill", "target": "concept:carousel-content-production", "relation": "README 将项目描述为从选题制作成封面和十页内页轮播的 Skill", "status": "source_claim", "evidence": "https://github.com/chengyi-ai/cy-carousel-skill/blob/5aa367f76499475fa9bba68f255e6da848a1d226/README.md"},
    {"source": "project:chengyi-ai/cy-carousel-skill", "target": "feature:source-and-license-tracking", "relation": "README 自述要求回查事实来源并记录素材来源、许可和校验信息", "status": "source_claim", "evidence": "https://github.com/chengyi-ai/cy-carousel-skill/blob/5aa367f76499475fa9bba68f255e6da848a1d226/README.md"},
    {"source": "project:chengyi-ai/cy-carousel-skill", "target": "feature:carousel-layout-checks", "relation": "README 自述提供排版、渲染、自动检查和打包流程，且不会自动发布", "status": "source_claim", "evidence": "https://github.com/chengyi-ai/cy-carousel-skill/blob/5aa367f76499475fa9bba68f255e6da848a1d226/README.md"},
    {"source": "project:chengyi-ai/cy-carousel-skill", "target": "license:mit-and-ofl", "relation": "固定版本 LICENSE 为 MIT，README 说明随附字体另按 SIL OFL 1.1 分发", "status": "verified", "evidence": "https://github.com/chengyi-ai/cy-carousel-skill/blob/5aa367f76499475fa9bba68f255e6da848a1d226/LICENSE"}
  ]
}
```
