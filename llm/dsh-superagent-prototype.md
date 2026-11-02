---
type: github
status: processed
created: 2026-11-02
record_kind: knowledge_card
card_id: dsh-superagent-prototype
subcategory: Agent
graph_include: true
summary: dsh-superagent 是为单个 GitHub 仓库工作的 DeepSeek Harness 编码 Agent 原型，可接收授权请求、创建任务并在独立会话中执行。
key_points:
- README 明确标为非官方研究原型，非生产就绪，并说明发布代码与相关论文实现并不相同。
- 授权策略支持 explicit、observe、auto 等接入模式；执行器以当前操作系统用户权限运行命令，默认提示不是安全边界。
- 仓库 MIT；文档未描述本机模型部署或 RX 9070 加速。
repositories:
- https://github.com/deepseek-ai/dsh-superagent-prototype
archive_manifests:
- storage/repositories/deepseek-ai/dsh-superagent-prototype/versions/6337fc823ce20251c8de8085948165c81aaa701e/manifest.json
discovery_urls:
- https://github.com/deepseek-ai/dsh-superagent-prototype
---

# dsh-superagent：DeepSeek Harness 编码 Agent 原型

## 项目要点

README 将 dsh-superagent 描述为面向一个 GitHub 仓库的主动编码 Agent bundle：监听 GitHub 和可选 Feishu；对被允许的请求创建 Ticket，在自己的 Agent 会话和工作目录中处理，再回到原对话答复，例如提交 pull request；网页面板呈现需要人工介入的事项。[README](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/README.md)

授权文档区分 explicit 请求与 inferred 候选；自动接收推断任务默认关闭，初始 observe 模式只记录“若启用自动模式会接受”的判断。明确请求仍可在各模式下工作。团队可以配置请求人、消息范围、接受模式和规则。[Authorization](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/docs/002-authorization.md)

## 限制

README 明确称这是非官方研究原型，非生产就绪；公开代码经过改编，不等同于团队内部版本或论文中实现，论文讨论的部分设计仍未实现。[README](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/README.md)

执行文档说明 Executor Session 在操作系统用户身份下无需审批即可运行命令，Worker 的工具与目录约定是默认行为而非安全边界；部署前必须审阅权限、隔离和模型/工具配置，不能仅依赖面板策略。[Execution](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/docs/003-execution.md)

README 将其打包在 DeepSeek Harness 中，没有描述本机模型权重、ROCm 或 RX 9070 加速路径。本机未安装或运行原型。固定版本根许可证为 MIT。[LICENSE](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/LICENSE)

## 来源

- Repository: https://github.com/deepseek-ai/dsh-superagent-prototype
- Discovery URL: https://github.com/deepseek-ai/dsh-superagent-prototype
- Capture record: llm/2026-11-02-005945.md
- Archived code: storage/repositories/deepseek-ai/dsh-superagent-prototype/mirror.git
- Commit: 6337fc823ce20251c8de8085948165c81aaa701e
- README: https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/README.md
- Authorization: https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/docs/002-authorization.md
- Execution: https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/docs/003-execution.md
- Archive manifest: storage/repositories/deepseek-ai/dsh-superagent-prototype/versions/6337fc823ce20251c8de8085948165c81aaa701e/manifest.json
- Checked: 2026-11-02; manifest reports complete, without warnings or submodules.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:deepseek-ai/dsh-superagent-prototype", "label": "dsh-superagent", "type": "project"},
    {"id": "capability:repository-coding-agent", "label": "单仓库编码 Agent", "type": "capability"},
    {"id": "policy:request-admission", "label": "explicit / observe / auto 请求接入", "type": "policy"},
    {"id": "execution:operator-user-privileges", "label": "以操作系统用户权限执行命令", "type": "execution"},
    {"id": "state:research-prototype", "label": "研究原型，非生产就绪", "type": "state"},
    {"id": "license:mit", "label": "MIT", "type": "license"}
  ],
  "edges": [
    {"source": "project:deepseek-ai/dsh-superagent-prototype", "target": "capability:repository-coding-agent", "relation": "README 描述监听请求、创建 Ticket 并在独立会话中执行仓库工作", "status": "source_claim", "evidence": "https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/README.md"},
    {"source": "project:deepseek-ai/dsh-superagent-prototype", "target": "policy:request-admission", "relation": "授权文档区分 explicit、observe 和 auto 接入模式", "status": "source_claim", "evidence": "https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/docs/002-authorization.md"},
    {"source": "project:deepseek-ai/dsh-superagent-prototype", "target": "execution:operator-user-privileges", "relation": "执行文档说明 Executor 以当前 OS 用户身份运行命令且默认约定不是安全边界", "status": "source_claim", "evidence": "https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/docs/003-execution.md"},
    {"source": "project:deepseek-ai/dsh-superagent-prototype", "target": "state:research-prototype", "relation": "README 明确标注非官方研究原型且非生产就绪", "status": "source_claim", "evidence": "https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/README.md"},
    {"source": "project:deepseek-ai/dsh-superagent-prototype", "target": "license:mit", "relation": "固定版本根许可证为 MIT", "status": "verified", "evidence": "https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/LICENSE"}
  ]
}
```
