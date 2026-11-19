---
type: github
status: processed
created: 2026-11-19
record_kind: knowledge_card
card_id: vane-gpt-image-skills
subcategory: 视觉设计与图片生成
graph_include: true
summary: 提供四个 GPT Image 2.6 创作技能，覆盖表情贴纸、电影海报、图书改编海报和微信红包封面。
key_points:
- 可单独安装或批量复制到 ~/.codex/skills/；安装脚本会拒绝覆盖已有目录。
- 微信封面导出依赖 Pillow，输出 957×1278 JPEG 且限制在 500,000 字节以内。
- 仓库声明 MIT；固定版本文档中的预览和安装检查不等同于完整生成或微信上传验收。
repositories:
- https://github.com/VaneAi888/vane-gpt-image-skills
- https://github.com/vaneai888/vane-gpt-image-skills
archive_manifests:
- storage/repositories/vaneai888/vane-gpt-image-skills/versions/dc515e79d925951de59d8cab9bf9aade788c53e7/manifest.json
discovery_urls:
- https://github.com/VaneAi888/vane-gpt-image-skills
---

# GPT Image 创作技能集

## 项目要点

固定版本包含四个 Codex 技能：GIF 表情贴纸、电影感海报、从图书构思电影海报、微信红包封面。安装器允许选择单个技能或批量安装到 `~/.codex/skills/`，遇到同名目标会拒绝覆盖。依据仓库 [README](https://github.com/VaneAi888/vane-gpt-image-skills/blob/dc515e79d925951de59d8cab9bf9aade788c53e7/README.md) 与安装文档。

微信封面技能以 Pillow 导出 3:4 裁切图，目标为 957×1278 JPEG，文件不超过 500,000 字节；仓库将其描述为符合微信封面要求的本地素材。依据固定版本 [微信封面技能文档](https://github.com/VaneAi888/vane-gpt-image-skills/blob/dc515e79d925951de59d8cab9bf9aade788c53e7/skills/wechat-red-packet-cover/SKILL.md)。

## 限制

仓库的测试说明记录了样例预览和临时安装检查；没有记录每种风格 16 张完整生成验收或真实微信上传验证。生成步骤依赖可用的 GPT Image 2.6 能力；微信技能的本地预览模拟官方版式，不是微信平台内的实际效果。仓库声明 [MIT 许可证](https://github.com/VaneAi888/vane-gpt-image-skills/blob/dc515e79d925951de59d8cab9bf9aade788c53e7/LICENSE)。

## 来源

- Repository: https://github.com/VaneAi888/vane-gpt-image-skills
- Discovery URL: https://github.com/VaneAi888/vane-gpt-image-skills
- Capture record: `tools/2026-11-18-111643.md`
- Archived code: `storage/repositories/vaneai888/vane-gpt-image-skills/`
- Commit: `dc515e79d925951de59d8cab9bf9aade788c53e7`
- Archive manifest: `storage/repositories/vaneai888/vane-gpt-image-skills/versions/dc515e79d925951de59d8cab9bf9aade788c53e7/manifest.json`
- Checked: 2026-11-19; fixed commit, README and referenced docs checked

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:vaneai888/vane-gpt-image-skills", "label": "GPT Image 创作技能集", "type": "project"},
    {"id": "tool:codex-skills", "label": "Codex Skills", "type": "tool"},
    {"id": "library:pillow", "label": "Pillow", "type": "library"},
    {"id": "platform:wechat", "label": "微信红包封面平台", "type": "platform"}
  ],
  "edges": [
    {"source": "project:vaneai888/vane-gpt-image-skills", "target": "tool:codex-skills", "relation": "提供四个可安装的图像创作技能", "status": "source_claim", "evidence": "https://github.com/VaneAi888/vane-gpt-image-skills/blob/dc515e79d925951de59d8cab9bf9aade788c53e7/README.md"},
    {"source": "project:vaneai888/vane-gpt-image-skills", "target": "library:pillow", "relation": "微信封面导出使用 Pillow", "status": "source_claim", "evidence": "https://github.com/VaneAi888/vane-gpt-image-skills/blob/dc515e79d925951de59d8cab9bf9aade788c53e7/skills/wechat-red-packet-cover/SKILL.md"},
    {"source": "project:vaneai888/vane-gpt-image-skills", "target": "platform:wechat", "relation": "目标是生成可用于微信红包封面的本地素材", "status": "source_claim", "evidence": "https://github.com/VaneAi888/vane-gpt-image-skills/blob/dc515e79d925951de59d8cab9bf9aade788c53e7/skills/wechat-red-packet-cover/SKILL.md"}
  ]
}
```
