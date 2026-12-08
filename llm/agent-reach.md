---
type: github
status: processed
created: 2026-12-09
record_kind: knowledge_card
card_id: agent-reach
subcategory: Agent 工具
graph_include: true
summary: Agent Reach 用一个 CLI 调用多站点搜索与阅读工具，README 将其定义为只读的 Agent 网络接入层。
key_points:
- 默认渠道包括 GitHub、YouTube、网页、V2EX 和 Bilibili；X、小红书等需选配或被标为实验渠道。
- 各渠道按首选与备用工具顺序运行；站点变化会影响可用性。
- 部分功能需要登录或 Groq/OpenAI 密钥；仓库快速安装链接指向滚动的 main 分支。
repositories:
- https://github.com/panniantong/agent-reach
archive_manifests:
- storage/repositories/panniantong/agent-reach/versions/8d9ecc1f5521fe7d223cde782aaa4005695e2671/manifest.json
discovery_urls:
- https://github.com/Panniantong/Agent-Reach
---

# Agent Reach：多站点搜索与阅读 CLI

## 项目要点

固定版本 README 将 Agent Reach 描述为统一调用不同站点工具的命令行层。agent-reach channels 列出可用渠道，agent-reach <渠道> <动作> 执行搜索或读取，agent-reach read <URL> 按链接选择渠道。各渠道按首选工具和失败备用工具的顺序工作。

README 将渠道分为默认、可选和实验三类。默认渠道包括 GitHub、YouTube、网页、V2EX 和 Bilibili；小红书、Reddit、LinkedIn、雪球、Boss、播客等需按需启用；X、Facebook 和 Instagram 被标为实验渠道。项目安全说明称其只搜索和读取，不发帖、评论、点赞或私信。

## 账号与依赖

部分渠道需要登录。README 称登录信息会按站点复制到 Agent Reach 的专用浏览器，原 Chrome 不变，并建议自动访问时使用小号。YouTube 语音转文字需要 Groq 或 OpenAI 密钥，小宇宙播客转写需要 Groq 密钥。渠道能力依赖对应工具、站点接口和登录状态。

README 的快速安装入口是 raw.githubusercontent.com/Panniantong/Agent-Reach/main/docs/install.md，指向滚动的 main，安装内容不固定在本卡归档的 commit。仓库 LICENSE 为 MIT。

## 限制与核实范围

实验渠道被项目标注为可能因平台反自动化措施而失效。仓库代码和 README 已按固定 commit 归档；本轮未运行安装器、部署渠道或验证站点连接，渠道能力和安全行为仍为项目文档声明。

## 来源

- Repository: https://github.com/Panniantong/Agent-Reach
- Fixed README: https://github.com/Panniantong/Agent-Reach/blob/8d9ecc1f5521fe7d223cde782aaa4005695e2671/README.md
- License: https://github.com/Panniantong/Agent-Reach/blob/8d9ecc1f5521fe7d223cde782aaa4005695e2671/LICENSE
- Discovery URL: https://github.com/Panniantong/Agent-Reach
- Capture record: llm/2026-12-09-041519.md
- Archived code: storage/repositories/panniantong/agent-reach/
- Commit: 8d9ecc1f5521fe7d223cde782aaa4005695e2671
- Archive: complete; no submodules or LFS objects.
- Checked: 2026-12-09

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id":"project:panniantong/agent-reach","label":"Agent Reach","type":"project"},
    {"id":"tool:agent-reach-cli","label":"Agent Reach CLI","type":"tool"},
    {"id":"capability:multi-site-reading","label":"多站点搜索与阅读","type":"capability"},
    {"id":"architecture:ordered-fallbacks","label":"渠道工具首选与备用顺序","type":"architecture"}
  ],
  "edges": [
    {"source":"project:panniantong/agent-reach","target":"tool:agent-reach-cli","relation":"用一个命令行入口调用站点渠道","status":"source_claim","evidence":"https://github.com/Panniantong/Agent-Reach/blob/8d9ecc1f5521fe7d223cde782aaa4005695e2671/README.md"},
    {"source":"project:panniantong/agent-reach","target":"capability:multi-site-reading","relation":"项目说明默认、可选和实验渠道可搜索或读取站点内容","status":"source_claim","evidence":"https://github.com/Panniantong/Agent-Reach/blob/8d9ecc1f5521fe7d223cde782aaa4005695e2671/README.md"},
    {"source":"project:panniantong/agent-reach","target":"architecture:ordered-fallbacks","relation":"每项站点动作按首选工具和备用工具顺序运行","status":"source_claim","evidence":"https://github.com/Panniantong/Agent-Reach/blob/8d9ecc1f5521fe7d223cde782aaa4005695e2671/README.md"}
  ]
}
```
