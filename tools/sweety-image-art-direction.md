---
type: github
status: processed
created: 2026-10-10
---

# Sweety Image Art Direction：图像美术指导 Skill

## Overview

这是一个需手动调用的 AI Skill，负责把“塑料感、光影不自然、画面凌乱”等反馈转成具体修改目标，并检查生成后的结果是否改变了身份、姿态、构图、配色或画风。README 明确实际图像生成/编辑由用户当前工具完成，该仓库不是独立图像模型。

## Category

软件与开发工具

## Source

- Project: https://github.com/threerocks/sweety-image-art-direction
- Capture record: `tools/2026-10-10-014900-github-threerocks-sweety-image-art-direction.md`
- Reviewed: 2026-10-15; repository README and available project/license documentation.

## Technology

- Skill 文档和规则为主，附带提示词、示例和安装说明；LICENSE 为 MIT。支持在 Codex skills 路径安装，要求保留仅手动触发设置。

## Architecture

- 先辨认影响主体的视觉问题，再明确本轮修正项与需要保留的元素，最后对照原图复查非目标变化；也支持只输出提示词而不生成图片。

## Relation To My Research

- 可以与图像生成/编辑工具配合，提升目标控制和迭代检查；和 Editorial Vision Studio 的前置视觉规划互补。

## Evaluation

中。定位清晰、边界说明充分，适合作为可复用的图像审阅指令；实际改善程度仍取决于底层生成/编辑模型，本次未安装或处理图像。

## Next Action

- [ ] 选择一张允许修改的测试图，比较“只给提示词”和实际编辑两种路径，并记录非目标变化。
