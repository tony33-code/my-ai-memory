---
type: github
status: processed
created: 2026-10-29
record_kind: knowledge_card
card_id: openduet
subcategory: 智能体与个人工作流
graph_include: true
summary: OpenDuet 是一个面向长任务的个人 Agent 工具；线程与记忆依赖 CopilotKit Intelligence，项目仍处于早期开发。
key_points:
  - 可连接 Gmail 和 Google Calendar，处理邮件、日历简报、后台任务，并对敏感操作配置审批。
  - 部署需要 Docker、Bun、模型 API key 和 CopilotKit Intelligence；外部服务的数据边界需另行核实。
  - 本机未部署，也未独立审计其凭证与审批安全性。
repositories:
- https://github.com/copilotkit/openduet
archive_manifests:
- storage/repositories/copilotkit/openduet/versions/677e0fcd148d80b99dd788c6d6f9c1c9f40a72db/manifest.json
discovery_urls:
- https://github.com/CopilotKit/OpenDuet
---

# OpenDuet：带审批的主动式个人 agent

## 项目要点

OpenDuet 是带操作审查机制的个人 Agent，面向需要跨多步处理的任务。它由 Agent 计划和执行，再由策略网关检查动作、记录审计信息，并在需要时暂停等待用户批准；使用前先选择模型服务和确认策略，完成任务后可以查看采取过的动作。

免费 Developer plan、默认模型、OpenAI-compatible endpoint 和 Anthropic provider 均按仓库配置说明提供；这些服务组合没有在本机部署核验。

策略网关据称会检查操作并写入审计记录；ask 设置会暂停并显示动作供拒绝或允许，发送、付款、签署和删除默认请求确认。凭证通过遮蔽输入框提交并加密保存也属于文档自述，尚未部署或做安全审计。

## 核实结果

- 固定版本 LICENSE 为 MIT License。
- 线程和长期记忆依赖 CopilotKit Intelligence；因此“自托管”不代表所有数据都留在本地。

## 判断

OpenDuet 的主要特点是把邮件分流、日历上下文、后台任务和 agent 操作审批放进一个个人工作流界面。它可以作为 agent 审批与长时间任务交互的实现参考，但依赖 CopilotKit Intelligence 和模型供应商，部署并非纯本地闭环。发送邮件、付款等动作涉及外部副作用；README 所述审批机制应在实际部署中验证后再信赖。

## 限制

- 未连接 Google 账户、模型供应商或 CopilotKit Intelligence，数据保存范围及审批保护仍待实测。
- README 的安全、凭证隔离和操作审批描述均未通过代码审查或渗透测试独立核验。
- 项目仍处早期开发阶段，接口、功能和依赖仍可能变化。
- 各连接器的权限边界、数据保留策略和具体费用需查对应服务文档。

## 相关项目

- 可与 [Harness 2](harness2.md) 等 agent 运行框架对照其长任务执行、工具权限、记忆和审批设计；目前没有证据表明二者直接依赖。

## 来源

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
