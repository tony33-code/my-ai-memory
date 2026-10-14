# Codex Agent Workflow - AI知识整理工作流设计


## 1. 目标


让 Codex 成为个人知识整理助手。


职责：

- 读取 Inbox
- 分析收藏内容
- 分类整理
- 生成知识卡片
- 建立关联


最终：

```
收藏

↓

AI理解

↓

知识库

↓

辅助研究和开发

```


---

# 2. 工作目录


仓库：

```
my-ai-memory
```


结构：


```
my-ai-memory

├── inbox

├── robotics

├── llm

├── papers

├── tools

└── reports

```


---

# 3. Codex启动方式


进入仓库：

```bash
cd my-ai-memory
```


启动：

```bash
codex
```


---

# 4. Inbox分析任务


典型任务：


```
分析 inbox 中所有未处理内容
```


Codex执行：


```
读取文件

↓

判断类型

↓

提取信息

↓

生成分析

↓

移动文件

```


---

# 5. 状态管理


每个文件使用 Front Matter。


例如：

```yaml
---
type: github
status: inbox
created: 2026-10-14
---
```


状态：


## inbox

刚收藏：

```
等待处理
```


---

## analyzing

正在分析：

```
AI处理中
```


---

## processed

完成：

```
已整理
```


---

## archived

归档：

```
低价值内容
```


---

# 6. GitHub项目分析流程


发现：

```
github.com/user/project
```


执行：


```
获取README

↓

分析目录结构

↓

查看依赖

↓

查看License

↓

查看Release

↓

总结技术路线

```


生成：

```
robotics/project-name.md
```


---

# 7. GitHub分析模板


```markdown
# Project Name


## Overview

项目简介


## Category

机器人 / AI / 工具


## Technology

- Python
- PyTorch
- ROS


## Architecture

模型结构：

训练方式：


## Relation To My Research

关联：

- MicroDuck
- VLA
- World Model


## Evaluation

价值:

★★★★★


## Next Action

- Clone
- Run
- Read Paper

```


---

# 8. X推文分析流程


输入：

```
X URL
```


分析：


```
获取Tweet内容

↓

识别主题

↓

提取链接

↓

分析观点

↓

关联已有知识

```


---

# 9. X分析模板


```markdown
# Tweet Topic


## Source

X


## Author


## Main Idea


## Technical Points


## Related Projects


## My Notes


## Value

★★★★★

```


---

# 10. 自动分类规则


根据内容：


## Robotics


关键词：

```
robot

robotics

VLA

ROS

Isaac

RL

```


移动：

```
robotics/
```


---

## LLM


关键词：

```
LLM

Agent

Transformer

RAG

MCP

```


移动：

```
llm/
```


---

## Papers


关键词：

```
paper

arxiv

research

```


移动：

```
papers/
```


---

# 11. 每日整理任务


建议：

每天：

```
Review Inbox
```


流程：

```
读取昨天新增文件

↓

分析价值

↓

生成总结

↓

更新知识库

```


输出：

```
reports/

2026-10-14-daily-summary.md

```


---

# 12. Daily Summary模板


```markdown
# Daily AI Research Summary


Date:


## Important Discoveries


1.

2.

3.


## Recommended Deep Dive


## Related Existing Knowledge


## Next Actions

```


---

# 13. 与Codex开发结合


以后可以直接询问：


## 查询知识


```
查找我收藏过的所有机器人强化学习项目
```


---

## 辅助开发


```
根据我的知识库设计microduck控制方案
```


---

## 技术调研


```
比较我收藏的所有VLA模型
```


---

# 14. 后续升级路线


## V1

Markdown + Git


## V2

自动AI整理


## V3

GitHub代码分析


## V4

Embedding


## V5

MCP知识库


最终：


```
Personal AI Research Agent

```


---

# 15. 设计原则


保持简单：

不要：

- 一开始部署复杂RAG
- 一开始维护数据库
- 一开始做知识图谱


优先：

```
采集稳定

↓

AI理解

↓

长期积累

```


让系统随着知识增长逐步升级。