---
type: github
status: processed
created: 2026-10-10
---

# cy-carousel：可核查的图文轮播制作 Skill

## Overview

这是一个面向 Claude Code/Codex 的 Python skill：把选题或论文制作成封面加 10 页内页（1440×1920）的轮播图，并交付标题、正文、置顶评论和来源清单。README 强调事实回溯、开放授权素材记录、自动检查和不自动发布。

## Category

软件与开发工具

## Source

- Project: https://github.com/chengyi-ai/cy-carousel-skill
- Capture record: `tools/2026-10-10-014200-github-chengyi-ai-cy-carousel-skill.md`
- Reviewed: 2026-10-15; repository README and available project/license documentation.

## Technology

- Python 3.10+；README 列出 Pillow 12.1+、numpy 2+、PyMuPDF；扫描书页文字框可选用 macOS Vision。代码和常规资源使用 MIT，字体资源另有 SIL OFL 1.1 说明。

## Architecture

- 流程包括选题比较、按一手资料核查、素材与许可登记、手工排版、渲染、红线/溢出检查和打包。scripts 下提供排版、渲染、检查和打包工具。

## Relation To My Research

- 适合作为知识内容生产的模板；它将来源证据、版权记录和页面检查放入交付流程，可与论文/热点资料收集结合。

## Evaluation

中高。README 展示了完整样例和可执行的质量控制步骤；但视觉效果、事实检查覆盖率和不同系统兼容性仍需实际使用验证，本次未安装运行。

## Next Action

- [ ] 从一个已确认来源的小主题开始，按 SKILL.md 跑完整流程；重点检查字体许可、图片素材许可和自动检查结果。
