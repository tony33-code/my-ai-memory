---
type: github
status: processed
created: 2026-10-29
record_kind: knowledge_card
card_id: openduet
subcategory: 智能体与个人工作流
graph_include: true
summary: OpenDuet 是基于 OpenBot 与 CopilotKit 的自托管主动式 agent。固定版本 README 自述可处理邮件、日历和后台任务，并通过策略审批危险操作；线程和记忆依赖
  CopilotKit Intelligence，项目标注为早期且仍在积极开发。
key_points:
- 固定归档 commit 为 677e0fcd148d80b99dd788c6d6f9c1c9f40a72db，代码归档完整且保留固定 commit 快照。
- README 自述包含 Gmail 和 Calendar、每日简报、任务运行、浏览器与可配置审批等能力。
- 启动需要 Docker、Bun 1.3+、Node、模型 API key 和 CopilotKit Intelligence 项目。
- README 将项目标注为 early development；记忆依赖 CopilotKit Intelligence，不能视为完全离线方案。
repositories:
- https://github.com/copilotkit/openduet
archive_manifests:
- storage/repositories/copilotkit/openduet/versions/677e0fcd148d80b99dd788c6d6f9c1c9f40a72db/manifest.json
discovery_urls:
- https://github.com/CopilotKit/OpenDuet
---

# OpenDuet：带审批的主动式个人 agent

## Overview

固定 commit 的根 README 将 OpenDuet 描述为建立在 OpenBot 和 CopilotKit 之上的开源、自托管主动式 agent。README 自述它能整理邮件与日历、生成早间简报，并在用户离开时通过独立浏览器和工作区继续执行任务；当操作需要审批或缺少用户输入时返回等待。项目在该版本明确标注为 early development、active development。

## Category

LLM Agent 与个人工作流

## Source

- Repository: https://github.com/CopilotKit/OpenDuet
- Discovery URL: https://github.com/CopilotKit/OpenDuet
- Capture record: `llm/2026-10-29-011337.md`
- Archived code: `storage/repositories/copilotkit/openduet/mirror.git`
- Captured commit: `677e0fcd148d80b99dd788c6d6f9c1c9f40a72db`
- README: https://github.com/CopilotKit/OpenDuet/blob/677e0fcd148d80b99dd788c6d6f9c1c9f40a72db/README.md
- License: https://github.com/CopilotKit/OpenDuet/blob/677e0fcd148d80b99dd788c6d6f9c1c9f40a72db/LICENSE
- Archive manifest: `storage/repositories/copilotkit/openduet/versions/677e0fcd148d80b99dd788c6d6f9c1c9f40a72db/manifest.json`
- Checked: 2026-10-29; the fixed-commit archive is complete.
- Access: root README and repository source are available; the runtime was not installed.

## Repository Description

README 的 quick start 要求 Docker、Bun 1.3 或更新版本、Node/npx、模型 API key 及 CopilotKit Intelligence 项目；该 Intelligence 项目用于线程和长期记忆，服务器没有对应 key 时不会启动。README 说免费 Developer plan 足够，默认模型可配置，也列出 OpenAI-compatible endpoint 与 Anthropic provider 的设置。

README 描述的工作流包括 Gmail 和 Google Calendar 连接、邮件分流、每日简报、可安排的后台任务、独立 Chromium 浏览器与工作区。README 声称所有操作经策略网关检查并写审计记录；设置为 ask 的操作会暂停并显示具体动作供拒绝或允许，默认对发送、付款、签署和删除操作请求确认。它也声称凭证通过遮蔽输入框提交并加密保存。上述均为仓库文档对功能和控制的自述，本次没有部署或安全审计。

## Verified Facts

- 固定 commit 为 `677e0fcd148d80b99dd788c6d6f9c1c9f40a72db`；README 标注项目处于 early development。
- 固定版本 LICENSE 为 MIT License。
- README 的安装步骤要求 Docker、Bun 1.3+、Node/npx、模型 API key 和 CopilotKit Intelligence key。
- README 明确指出线程与记忆依赖 CopilotKit Intelligence；因此“自托管”不能推导为所有数据完全本地化。

## Analysis

OpenDuet 的主要特点是把邮件分流、日历上下文、后台任务和 agent 操作审批放进一个个人工作流界面。它可以作为 agent 审批与长时间任务交互的实现参考，但依赖 CopilotKit Intelligence 和模型供应商，部署并非纯本地闭环。发送邮件、付款等动作涉及外部副作用；README 所述审批机制应在实际部署中验证后再信赖。

## Unknowns and Limits

- 本次未安装、启动或连接 Google 账户、模型供应商及 CopilotKit Intelligence。
- README 的安全、凭证隔离和操作审批描述均未通过代码审查或渗透测试独立核验。
- 项目 README 标注早期开发，接口、功能和依赖仍可能变化。
- 各连接器的权限边界、数据保留策略和具体费用需查对应服务文档。

## Relation To My Research

- 可与 [Harness 2](harness2.md) 等 agent 运行框架对照其长任务执行、工具权限、记忆和审批设计；目前没有证据表明二者直接依赖。

## Research Value and Risks

对个人 agent 操作审批和后台任务设计有参考价值。部署时应重点核对外部记忆服务的数据流、模型 API 的数据处理方式，以及每种连接器的授权范围；在确认这些边界前不应连接高敏账户。

## Next Action

- [ ] 若要试用，先在隔离环境部署，使用测试邮箱和最小权限连接器，逐项验证动作审批、审计记录与数据保留。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:copilotkit/openduet", "label": "OpenDuet", "type": "project"},
    {"id": "concept:proactive-agent-workflow", "label": "主动式 agent 工作流", "type": "concept"},
    {"id": "service:copilotkit-intelligence", "label": "CopilotKit Intelligence", "type": "service"}
  ],
  "edges": [
    {"source": "project:copilotkit/openduet", "target": "concept:proactive-agent-workflow", "relation": "README 描述每日简报、邮件分流和离线期间继续工作的任务流程", "status": "source_claim", "evidence": "https://github.com/CopilotKit/OpenDuet/blob/677e0fcd148d80b99dd788c6d6f9c1c9f40a72db/README.md"},
    {"source": "project:copilotkit/openduet", "target": "service:copilotkit-intelligence", "relation": "README 说明线程和记忆由 CopilotKit Intelligence 提供", "status": "source_claim", "evidence": "https://github.com/CopilotKit/OpenDuet/blob/677e0fcd148d80b99dd788c6d6f9c1c9f40a72db/README.md"}
  ]
}
```
