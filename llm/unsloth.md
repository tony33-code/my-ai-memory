---
type: github
status: processed
created: 2026-11-02
record_kind: knowledge_card
card_id: unsloth
subcategory: 本地模型与训练
graph_include: true
summary: Unsloth 将本地模型运行、微调和 OpenAI 兼容服务放在桌面应用、Studio 与 Core 工具链中；固定版本 README 声称支持
  AMD GPU。
key_points:
- README 提供 AMD 专用 ROCm Docker 镜像，并列出 llama.cpp 的 ROCm、Vulkan、CPU 等后端；未验证 RX 9070。
- Windows 安装文档提示需先安装 torchao，避免安装命令选中旧版 Unsloth。
- Core 采用 Apache-2.0，Studio UI 等可选组件采用 AGPL-3.0。
repositories:
- https://github.com/unslothai/unsloth
archive_manifests:
- storage/repositories/unslothai/unsloth/versions/df961044431251abcaca05e812f79a636439975f/manifest.json
discovery_urls:
- https://github.com/unslothai/unsloth
---

# Unsloth：本地模型运行与训练

## 项目要点

Unsloth 是一套本地模型工具链，包含桌面应用、Studio Web UI 和代码版 Core，覆盖模型运行、微调、导出与服务接入。它的定位是让用户从选择模型和运行环境开始，继续完成推理或微调，再把模型导出或通过 OpenAI 兼容 API 提供给其他应用；README 还列出用 `unsloth start codex` 等入口连接 Agent 的方式。[README](https://github.com/unslothai/unsloth/blob/df961044431251abcaca05e812f79a636439975f/README.md)

简要使用路径是按需要选择桌面界面或 Python Core，准备模型与数据后运行推理/微调任务，之后导出模型或启动 API 服务；具体 GPU 与安装路径见下文项目文档说明。

README 自述支持 AMD GPU，并提供 `unsloth/unsloth-rocm` Docker 镜像；llama.cpp 可选 ROCm、Vulkan、CPU、CUDA 或自动后端。安装指南将 AMD/Intel GPU 安装引向专门文档。[README](https://github.com/unslothai/unsloth/blob/df961044431251abcaca05e812f79a636439975f/README.md)

## 限制

README 未点名 RX 9070，也没有证明该卡在特定操作系统、驱动、ROCm/Vulkan 组合下可用或达到特定性能。对这台 9070 设备而言，它是值得验证的本地推理/微调候选；目前只有项目兼容性自述，没有本机实测。

Windows 安装部分提醒先安装 torchao；否则单步安装可能解析到旧版 Unsloth。许可证分层：README 将 Core 描述为 Apache-2.0，Studio UI 等可选组件为 AGPL-3.0；使用具体组件时应核对对应许可文件。[README License](https://github.com/unslothai/unsloth/blob/df961044431251abcaca05e812f79a636439975f/README.md)

本机未安装 Unsloth、下载模型或运行推理/训练。代码快照固定在单个 commit，未保留 Git 历史；清理前镜像为 1,597,659,398 字节，浅快照为 55,379,641 字节，无子模块或 LFS 对象。

## 判断

Unsloth 与 RX 9070 的关联来自 README 对 AMD GPU 和 ROCm/Vulkan 路径的自述。后续应先按操作系统选择 ROCm 或 Vulkan 安装路径，再用目标模型做驱动识别、显存占用和生成/训练验证；单凭项目列出 AMD 支持不足以确认该型号可用。

## 来源

- Repository: https://github.com/unslothai/unsloth
- Discovery URL: https://github.com/unslothai/unsloth
- Capture record: `llm/2026-10-29-221606.md`
- Archived code: `storage/repositories/unslothai/unsloth/mirror.git`
- Commit: `df961044431251abcaca05e812f79a636439975f`
- README: https://github.com/unslothai/unsloth/blob/df961044431251abcaca05e812f79a636439975f/README.md
- LICENSE: https://github.com/unslothai/unsloth/blob/df961044431251abcaca05e812f79a636439975f/LICENSE
- Archive manifest: `storage/repositories/unslothai/unsloth/versions/df961044431251abcaca05e812f79a636439975f/manifest.json`
- Checked: 2026-11-02; manifest reports complete. Only commit `df961044` is retained.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:unslothai/unsloth", "label": "Unsloth", "type": "project"},
    {"id": "capability:local-model-inference-and-training", "label": "本地模型推理与微调", "type": "capability"},
    {"id": "hardware:amd-gpu", "label": "AMD GPU", "type": "hardware"},
    {"id": "backend:rocm", "label": "ROCm 后端", "type": "backend"},
    {"id": "backend:vulkan", "label": "Vulkan 后端", "type": "backend"},
    {"id": "license:apache-2.0", "label": "Apache-2.0（Core）", "type": "license"},
    {"id": "license:agpl-3.0", "label": "AGPL-3.0（部分可选组件）", "type": "license"}
  ],
  "edges": [
    {"source": "project:unslothai/unsloth", "target": "capability:local-model-inference-and-training", "relation": "README 描述本地模型推理、微调、导出和 OpenAI 兼容 API", "status": "source_claim", "evidence": "https://github.com/unslothai/unsloth/blob/df961044431251abcaca05e812f79a636439975f/README.md"},
    {"source": "project:unslothai/unsloth", "target": "hardware:amd-gpu", "relation": "README 自述支持 AMD GPU，并提供 ROCm 镜像", "status": "source_claim", "evidence": "https://github.com/unslothai/unsloth/blob/df961044431251abcaca05e812f79a636439975f/README.md"},
    {"source": "project:unslothai/unsloth", "target": "backend:rocm", "relation": "README 列出 AMD 专用 ROCm Docker 镜像及 ROCm 后端", "status": "source_claim", "evidence": "https://github.com/unslothai/unsloth/blob/df961044431251abcaca05e812f79a636439975f/README.md"},
    {"source": "project:unslothai/unsloth", "target": "backend:vulkan", "relation": "README 列出可选 Vulkan 后端", "status": "source_claim", "evidence": "https://github.com/unslothai/unsloth/blob/df961044431251abcaca05e812f79a636439975f/README.md"},
    {"source": "project:unslothai/unsloth", "target": "license:apache-2.0", "relation": "README 将 Core 许可标为 Apache-2.0", "status": "source_claim", "evidence": "https://github.com/unslothai/unsloth/blob/df961044431251abcaca05e812f79a636439975f/README.md"},
    {"source": "project:unslothai/unsloth", "target": "license:agpl-3.0", "relation": "README 将 Studio UI 等部分可选组件许可标为 AGPL-3.0", "status": "source_claim", "evidence": "https://github.com/unslothai/unsloth/blob/df961044431251abcaca05e812f79a636439975f/README.md"}
  ]
}
```
