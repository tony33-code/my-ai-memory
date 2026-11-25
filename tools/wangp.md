---
type: github
status: processed
created: 2026-11-25
record_kind: knowledge_card
card_id: wangp
subcategory: AI 视频与动画制作
graph_include: true
summary: WanGP 是本地 GPU 多模态创作工作台，汇集视频、图像、音频与 3D 模型，并提供 Web UI、任务队列和 Agent 接口。
key_points:
- README 列出 Deepy 助手、CLI/headless 模式、API 与 MCP 接口；可将生成和后处理组合为工作流。
- 项目文档声明支持多代 AMD GPU，但 RDNA4 ROCm 优化仍属实验阶段，AMD GPU 上的内核执行尚未验证。
- WanGP Community License 2.0 限制收费托管、API/SaaS、白标和 OEM；第三方模型与权重另受各自许可约束。
repositories:
- https://github.com/deepbeepmeep/WanGP
- https://github.com/deepbeepmeep/wangp
archive_manifests:
- storage/repositories/deepbeepmeep/wangp/versions/de32e90c5e37f263cc73d5c55beb281fad0e4eed/manifest.json
discovery_urls:
- https://github.com/deepbeepmeep/WanGP
---

# WanGP

## 项目要点

固定版本 README 将 WanGP 定位为本机运行的多模态生成应用，模型类别包含视频、图像、音频/语音、3D 与交互式场景；Web UI 管理生成结果、队列、插件和模型配置，另提供无头批处理与 API/MCP 接入。Deepy 是其本地创作助手，可编排生成、检查和后处理步骤。

README 称部分模型可在 4 GB 显存下运行，并称交互世界可从 8 GB 显存起步；这些是按模型、分辨率、量化和设置变化的项目说明，不是通用显存门槛。本轮未安装或实测性能。

## 硬件与许可限制

- README 列出 AMD RDNA 2、3、3.5、4 支持。固定版本的安装文档进一步说明：RDNA4 的 ROCm 10 WGPKernels 属实验项；AMD wheel 通过安装和库加载检查，但 GPU 内核执行尚未验证。Windows AMD 的预编译 HIP helper 也标为实验性。详见 [安装指南](https://github.com/deepbeepmeep/WanGP/blob/de32e90c5e37f263cc73d5c55beb281fad0e4eed/docs/INSTALLATION.md)。
- 固定版本使用 WanGP Community License 2.0：个人、研究和企业内部使用可免费；收费托管、付费 API/SaaS、白标、OEM 或把 WanGP 作为收费产品功能提供，需另行取得书面许可。直接销售或许可生成作品时须按许可署名。代码许可不覆盖另有条款的模型、权重、数据集和第三方组件。
- 本轮只核对固定版本 README、安装文档、许可和归档；未在 AMD 或 NVIDIA 硬件上运行项目。

## 来源

- Repository: https://github.com/deepbeepmeep/WanGP
- Discovery URL: https://github.com/deepbeepmeep/WanGP
- Capture record: `tools/2026-11-23-181846.md`
- Archived code: `storage/repositories/deepbeepmeep/wangp/`
- Commit: `de32e90c5e37f263cc73d5c55beb281fad0e4eed`
- README: https://github.com/deepbeepmeep/WanGP/blob/de32e90c5e37f263cc73d5c55beb281fad0e4eed/README.md
- Installation: https://github.com/deepbeepmeep/WanGP/blob/de32e90c5e37f263cc73d5c55beb281fad0e4eed/docs/INSTALLATION.md
- License: https://github.com/deepbeepmeep/WanGP/blob/de32e90c5e37f263cc73d5c55beb281fad0e4eed/LICENSE.txt
- Checked: 2026-11-25
- Archive: complete, 4,061 paths; one-commit shallow snapshot after the Git mirror exceeded 100 MB; no submodules or LFS pointers.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:deepbeepmeep/wangp", "label": "WanGP", "type": "project"},
    {"id": "workflow:local-multimodal-generation", "label": "本地多模态生成", "type": "workflow"},
    {"id": "interface:agent-mcp", "label": "Agent / MCP 接口", "type": "interface"}
  ],
  "edges": [
    {"source": "project:deepbeepmeep/wangp", "target": "workflow:local-multimodal-generation", "relation": "集成视频、图像、音频和 3D 生成工作流", "status": "source_claim", "evidence": "https://github.com/deepbeepmeep/WanGP/blob/de32e90c5e37f263cc73d5c55beb281fad0e4eed/README.md"},
    {"source": "project:deepbeepmeep/wangp", "target": "interface:agent-mcp", "relation": "提供 headless、API 和 MCP 访问方式", "status": "source_claim", "evidence": "https://github.com/deepbeepmeep/WanGP/blob/de32e90c5e37f263cc73d5c55beb281fad0e4eed/README.md"}
  ]
}
```
