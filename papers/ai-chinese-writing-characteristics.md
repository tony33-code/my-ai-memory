---
type: github
status: processed
created: 2026-10-10
---

# 中文 AI 写作特征实测：语料对照与去 AI 味 Skill

## Overview

仓库发布了一份关于中文生成文本特征的研究说明和配套 skill。作者报告用 629 篇文章、约 283 万汉字，对比 300 篇模型文本与 329 篇人类文本，检验 26 个常见“AI 文风”候选特征；README 报告其中 11 项形成规则，并记录了早期测量错误和修正过程。

## Category

研究说明 / 中文语言学与 LLM

## Source

- Project: https://github.com/larashero3-dotcom/lieflat-less-ai-tone
- Research note: https://github.com/larashero3-dotcom/lieflat-less-ai-tone/blob/main/RESEARCH.md
- Capture record: `papers/2026-10-10-015200-github-larashero3-dotcom-lieflat-less-ai-tone.md`
- Reviewed: 2026-10-15; repository README and available project/license documentation.

## Technology

- 研究说明与规则/正则脚本均在仓库内；项目 LICENSE 为 MIT。作者说明原始语料未入库，理由是版权与隐私，公开的是方法、切分和判定规则。

## Architecture

- 文档按模型/人类对照、文本切分、分母选择、倍率阈值和可定位规则组织；skill 再把这些规则转成文本修改提示。作者强调先抽样检查规则命中，不只看总体频率。

## Relation To My Research

- 与 LLM 写作评估、中文语言学和可复核的生成文本判定相关；特别适合研究“统计差异是否能转化为安全可操作的改写规则”。

## Evaluation

中。研究说明主动承认语料不可由第三方核验，这是实质限制；本次只核对仓库 README/RESEARCH.md，没有复算语料统计，也未确认经过同行评审。因此数值应视为作者报告，方法公开程度高于数据可复现性。

## Next Action

- [ ] 先读 RESEARCH.md 的可复现性与局限章节，再审阅脚本中的正则和抽样策略；不要把单一规则当作可靠 AI 检测器。
