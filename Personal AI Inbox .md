# Personal AI Inbox —— 个人 AI 知识收集与分析系统

## 1. 项目目标

建立一个属于自己的 AI 知识收集系统，用于解决日常浏览 X、GitHub、论文、技术文章时：

- 快速保存感兴趣的内容
- 避免使用聊天软件作为临时收藏夹
- 自动形成结构化知识
- 支持多个电脑访问
- 支持 Codex / Claude Code / Muse 等 AI 工具调用分析

最终目标：

> 手机负责快速采集，GitHub 负责存储，AI 负责整理，Codex 负责使用。


---

# 2. 当前痛点

目前工作流：

```
iPhone 浏览 X / GitHub

↓

复制链接

↓

发送到钉钉个人聊天

↓

第二天电脑打开整理

↓

手动复制给 AI 分析
```

存在问题：

## 2.1 信息没有结构化

钉钉只能保存：

```
URL
时间
文本
```

无法知道：

- 这是机器人项目
- 这是论文
- 这是代码仓库
- 是否值得研究


## 2.2 AI无法直接访问

无法直接询问：

> 我最近收藏了哪些机器人项目？

> 我的收藏中有哪些 VLA 模型？

> 哪些 GitHub 项目值得深入研究？


## 2.3 多设备同步困难

需要：

- 家庭电脑
- 工作电脑
- 笔记本

访问同一份知识。


---

# 3. 总体架构


```
                iPhone

        X / GitHub / Web

                |
                |
             分享菜单

                |
                ↓

        iOS Shortcut

        "AI Inbox"

                |
                |
                ↓

       GitHub Private Repo


                |
        -----------------

        |               |

     Markdown        Codex

     Knowledge       Claude

     Base            Muse


```


---

# 4. 核心设计原则


## 4.1 手机只负责采集

手机端不要做复杂操作。

目标：

看到内容：

```
分享

↓

AI Inbox

↓

完成
```

不需要：

- 分类
- 写笔记
- 添加标签


---

## 4.2 Markdown作为核心格式

所有数据最终保存为 Markdown。


原因：

- 人类可读
- Git友好
- AI友好
- 不绑定平台
- 容易迁移


---

## 4.3 GitHub作为知识仓库


使用：

```
Private Repository
```

保存个人知识。


优势：

- 多电脑同步
- 版本管理
- AI容易读取
- 长期稳定


---

# 5. GitHub仓库结构


推荐：

```
my-ai-memory

│
├── inbox
│
│   ├── 2026-10-14-openvla.md
│   ├── 2026-10-14-microduck.md
│
│
├── robotics
│
│   ├── microduck.md
│   ├── openvla.md
│
│
├── llm
│
│   ├── agents.md
│
│
├── papers
│
│
├── tools
│
│
└── README.md

```


---

# 6. Inbox数据格式


手机收藏生成：

例如：

`inbox/2026-10-14-openvla.md`


```markdown
---
type: x
status: inbox
date: 2026-10-14
---

# OpenVLA


## Source

X


## URL

https://x.com/example


## Captured Content

Open source VLA model released...


## Notes

待AI分析

```


---

# 7. GitHub项目收藏格式


例如：

`inbox/microduck_rl.md`


```markdown
---
type: github
status: inbox
date: 2026-10-14
---


# MicroDuck RL


## URL

https://github.com/pollen-robotics/microduck_rl


## Source

GitHub


## Notes

机器人强化学习项目，待分析

```


---

# 8. AI整理流程


## 原始状态


```
inbox

↓

等待分析

```


AI处理：

```
读取Inbox

↓

判断类型

↓

分析内容

↓

生成知识卡片

↓

移动到对应目录

```


例如：


输入：

```
microduck_rl
```


输出：


```
robotics/microduck_rl.md

```


内容：

```markdown
# MicroDuck RL


## 项目定位

机器人强化学习框架


## 技术

- PyTorch
- PPO
- IsaacGym


## 关联项目

- OpenVLA
- LeRobot


## 研究价值

★★★★★


## 下一步

- 搭建环境
- 测试训练流程

```


---

# 9. iPhone快捷指令设计


名称：

```
AI Inbox
```


触发：

```
分享菜单
```


支持输入：

```
URL

Text

Safari网页
```


流程：


```
获取分享内容

↓

生成Markdown

↓

调用GitHub API

↓

创建文件

↓

Commit

↓

返回成功

```


用户体验：

```
X

↓

分享

↓

AI Inbox

↓

✓ 已保存

```


---

# 10. Codex使用方式


电脑：

进入仓库：

```bash
cd my-ai-memory
```

启动：

```bash
codex
```


示例：

## 查询收藏


```
分析我最近收藏的机器人项目
```


AI读取：

```
inbox/

robotics/

papers/

```


输出：

```
发现：

1. MicroDuck RL
2. OpenVLA
3. LeRobot


推荐优先研究：

MicroDuck RL

原因：

与你机器人复现计划高度相关
```


---

# 11. 后续升级路线


## V1：收藏系统

目标：

```
iPhone

↓

GitHub Markdown

↓

Codex读取

```


---

## V2：AI自动整理


增加：

- 自动分类
- 自动摘要
- 标签生成


---

## V3：GitHub/X分析


GitHub：

自动获取：

- README
- Stars
- License
- 文件结构
- Issue


X：

自动分析：

- Thread
- 作者
- 外链
- 技术观点


---

## V4：RAG知识库


增加：


```
Markdown

↓

Embedding

↓

Vector Database

↓

MCP

↓

AI Agent

```


实现：

```
搜索我的全部AI研究资料
```


---

## V5：个人AI研究助手


最终：

```
我的收藏

↓

AI理解

↓

形成知识网络

↓

辅助研究

↓

辅助编码

```


---

# 12. 推荐技术栈


## 手机端

- iOS Shortcuts


## 存储

- GitHub Private Repository


## 数据格式

- Markdown


## AI工具

- Codex
- Claude Code
- Muse


## 后续扩展

- MCP Server
- Qdrant
- Embedding Model
- RAG Pipeline


---

# 13. 最终目标


打造一个：

> 属于自己的 AI Research Memory System


它能够：

- 自动保存每天发现的信息
- 理解收藏内容
- 建立个人知识体系
- 辅助 AI 编程
- 支持长期研究积累


最终形成：

```
个人信息流

↓

个人知识库

↓

个人AI助手

```