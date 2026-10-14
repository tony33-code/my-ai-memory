# iOS Shortcut Implementation - AI Inbox采集入口设计

## 1. 目标

实现一个 iPhone 快捷入口：

> 在 X、GitHub、Safari 等 App 中，通过系统分享菜单，一键将链接保存到个人 AI Inbox。

用户操作：

```
打开内容

↓

点击分享

↓

选择 AI Inbox

↓

完成
```

不需要：

- 打开笔记软件
- 手动复制链接
- 输入标题
- 添加标签


---

# 2. 整体流程


```
iPhone

X / GitHub / Safari

        |
        |
        ↓

iOS Share Sheet

        |
        |
        ↓

AI Inbox Shortcut

        |
        |
        ↓

GitHub API

        |
        |
        ↓

Private Repository

        |
        |
        ↓

inbox/*.md

```


---

# 3. Shortcut输入配置


快捷指令名称：

```
AI Inbox
```


开启：

```
在共享表单中显示
```

支持类型：

```
URL

文本

Safari网页

```


---

# 4. Shortcut执行流程


## Step 1：获取分享内容


输入：

```
Shortcut Input
```


可能得到：

URL:

```
https://github.com/example/project
```


或者：

X:

```
https://x.com/user/status/123456
```


---

## Step 2：识别类型


根据URL判断：


### GitHub

条件：

```
contains github.com
```


类型：

```
github
```


---

### X


条件：

```
contains x.com
```


类型：

```
x
```


---

### 其他网页


类型：

```
web
```


---

# 5. Markdown生成


生成模板：


```markdown
---
type: github
status: inbox
created: 2026-10-14
---

# Title


## URL

https://github.com/example/project


## Source

GitHub


## Captured Content

用户收藏内容


## AI Status

Waiting Analysis

```


---

# 6. GitHub API上传


调用：

```
GitHub Contents API
```


目标：

```
/inbox/YYYY-MM-DD-title.md
```


请求：

```
POST

/repos/{owner}/{repo}/contents/{path}

```


内容：

```
base64 encoded markdown
```


---

# 7. GitHub Token权限


创建 Fine-grained Token。


权限：

```
Repository permissions

Contents:
Read and Write

```


不要给予：

```
Admin

Delete

Workflow

```


遵循最小权限原则。


---

# 8. 文件命名规则


格式：

```
YYYY-MM-DD-source-title.md
```


示例：

```
2026-10-14-github-microduck-rl.md

2026-10-14-x-openvla.md

```


---

# 9. 错误处理


如果上传失败：

显示：

```
AI Inbox 保存失败

请检查网络或GitHub权限

```


如果成功：

显示：

```
✓ 已保存到 AI Inbox

```


---

# 10. 后续增强


## 自动获取标题


GitHub：

读取：

```
repo name
README title
```


X：

读取：

```
tweet text
```


---

## 自动截图保存


未来可以增加：

```
Screenshot

↓

上传

↓

Markdown引用
```


---

## 添加快速备注


分享时询问：

```
为什么收藏？

```


保存：

```
user_note
```


---

# 11. 第一版目标


第一版只实现：

```
URL

↓

Markdown

↓

GitHub

↓

Codex读取

```


不要一开始加入：

- AI摘要
- 向量数据库
- 自动分类


先保证采集稳定。