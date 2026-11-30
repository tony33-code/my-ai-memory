---
record_kind: topic_summary
reader_include: true
checked: 2026-11-30
summary: >-
  比较 Agent 配置、任务编排、审批、桌面与手机操作、账号隔离和专用工具，帮助按工作边界组合组件。
related_cards:
  - llm/claude-quickstarts.md
  - llm/cli-anything.md
  - llm/dsh-superagent-prototype.md
  - llm/harness2.md
  - llm/openduet.md
  - llm/openmausbot.md
  - llm/patent-disclosure-skill.md
  - tools/agent-desktop.md
  - tools/google-artemis.md
  - tools/lcu-computer-use.md
  - tools/mika-android-ai-assistant.md
  - tools/multi-agent-account-manager.md
  - tools/omarchy.md
  - tools/openbot.md
  - tools/phone-harness-mcp.md
---

# Agent 运行时、编排与电脑操作

这些项目位于不同层。选型时先确定 Agent 是在“获得工具”“跨任务调度”还是“操作真实界面”，再决定是否需要本地模型、隔离工作区和逐动作审批。

| 层次 | 代表资料 | 解决的问题 |
| --- | --- | --- |
| Harness 与开发入口 | [Harness2](../llm/harness2.md)、[Claude Quickstarts](../llm/claude-quickstarts.md)、[CLI-Anything](../llm/cli-anything.md) | 组织提示词、工具、技能或生成软件专用 CLI |
| 多步任务与协作 | [OpenMausBot](../llm/openmausbot.md)、[OpenDuet](../llm/openduet.md)、[dsh-superagent](../llm/dsh-superagent-prototype.md) | 管理项目、长任务、分派会话和审批；dsh 明确属于非生产原型 |
| 界面观察与操作 | [agent-desktop](../tools/agent-desktop.md)、[Google ARTEMIS](../tools/google-artemis.md)、[Mika](../tools/mika-android-ai-assistant.md)、[Phone Harness MCP](../tools/phone-harness-mcp.md)、[LCU](../tools/lcu-computer-use.md) | 让 Agent 观察或操作桌面、Android 或云端模拟设备 |
| 工作区与账号隔离 | [OpenBot](../tools/openbot.md)、[叠号](../tools/multi-agent-account-manager.md)、[Omarchy](../tools/omarchy.md) | 组织本机 Agent 会话、服务账号或 Linux 开发环境 |
| 专业任务流程 | [中国专利.skill](../llm/patent-disclosure-skill.md) | 把具体领域的输入、审阅和文档步骤封装成技能 |

实施顺序建议是先限定可访问的文件、账号和命令，再确定哪些操作需要用户确认，最后选择对应的 Agent 接口。`OpenBot` 默认权限、`dsh-superagent` 的执行权限和各类手机/桌面代理的审批行为并不相同，应以各自卡片记录的权限模型为准；“本地优先”也不自动表示离线或受限访问。

**证据范围**　2026-11-30 核对上述 15 张正式卡片和归档说明。功能为项目文档所述；未将项目自报评测当作本机验收结果。
