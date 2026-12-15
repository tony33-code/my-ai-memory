---
type: github
status: processed
created: 2026-12-15
record_kind: knowledge_card
card_id: llm-asm
subcategory: 低层级推理与系统
graph_include: true
summary: llm.asm 是一组以 x86-64 NASM 为主的推理、裸机 OS 与低层级 AI 工程；旗舰项目面向 UEFI 和 NVIDIA Ampere
  GPU。
key_points:
- README 将旗舰 UEFI 版本定位为 RTX 30 系列/Ampere 裸机推理系统，要求用户另备模型权重和 PLE 文件。
- 同一仓库还包含 Linux GPU 引擎、纯汇编 CPU 推理、裸机 CPU OS、Mini-GPT 训练器、hypervisor 与 eBPF 项目。
- 性能数字和硬件兼容性均为固定版本 README 的项目声明，本轮未复跑。
repositories:
- https://github.com/alesha-pro/llm.asm
archive_manifests:
- storage/repositories/alesha-pro/llm.asm/versions/094b7ad6df33294cef7c4dde42788f6a184f21ab/manifest.json
discovery_urls:
- https://github.com/alesha-pro/llm.asm
---

# llm.asm：裸机 AI 系统与汇编推理引擎

## 项目要点

固定版本 README 将仓库旗舰项目描述为 x86-64 NASM 与手写 NVIDIA Ampere SASS 构成的 UEFI Ring-0 AI 系统。项目称其可在 RTX 30 系列/Ampere GPU 上从 UEFI 启动，在不依赖 Linux、CUDA、NVIDIA 驱动和 libc 的环境运行 Qwen4-35B-A3B；README 报告支持 65,536-token 上下文，并列出单张 RTX 3090 上的显存占用与生成速度。

仓库还包含 Linux 静态 GPU 推理引擎、纯汇编 CPU 推理、裸机 CPU OS、Mini-GPT 训练器、AMD SVM hypervisor、Linux eBPF LSM，以及共享汇编核心和测试工具。README 给出分模块构建步骤；旗舰 UEFI 镜像需要用户提供模型 GGUF 与 PLE 权重文件，并按对应目标配置构建。该仓库因此同时覆盖推理引擎、操作系统和硬件底层实验。

仓库 LICENSE 为 MIT。

## 限制与核实范围

旗舰裸机路径依赖特定 UEFI 启动环境和 NVIDIA Ampere 硬件；其他模块有各自的硬件、内核和构建要求。README 所列性能、兼容性和测试结果属于项目在固定版本中的自述，本轮未在目标硬件上复现或运行测试套件。代码已按固定 commit 归档，manifest 报告 complete，未列出警告或子模块。

## 来源

- Repository: https://github.com/alesha-pro/llm.asm
- Fixed README: https://github.com/alesha-pro/llm.asm/blob/094b7ad6df33294cef7c4dde42788f6a184f21ab/README.md
- License: https://github.com/alesha-pro/llm.asm/blob/094b7ad6df33294cef7c4dde42788f6a184f21ab/LICENSE
- Discovery URL: https://github.com/alesha-pro/llm.asm
- Capture record: llm/2026-12-15-005927.md
- Archived code: storage/repositories/alesha-pro/llm.asm/
- Commit: 094b7ad6df33294cef7c4dde42788f6a184f21ab
- Archive: complete; no warnings or submodules reported.
- Checked: 2026-12-15

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id":"project:alesha-pro/llm.asm","label":"llm.asm","type":"project"},
    {"id":"architecture:uefi-ring0-inference","label":"UEFI Ring-0 推理系统","type":"architecture"},
    {"id":"hardware:nvidia-ampere","label":"NVIDIA Ampere GPU","type":"hardware"},
    {"id":"model:qwen4-35b-a3b","label":"Qwen4-35B-A3B","type":"model"},
    {"id":"capability:assembly-ai-systems","label":"汇编实现的推理与系统项目","type":"capability"}
  ],
  "edges": [
    {"source":"project:alesha-pro/llm.asm","target":"architecture:uefi-ring0-inference","relation":"README 将旗舰项目描述为从 UEFI 启动的 Ring-0 AI 系统","status":"source_claim","evidence":"https://github.com/alesha-pro/llm.asm/blob/094b7ad6df33294cef7c4dde42788f6a184f21ab/README.md"},
    {"source":"architecture:uefi-ring0-inference","target":"hardware:nvidia-ampere","relation":"旗舰裸机推理路径面向 RTX 30 系列/Ampere GPU","status":"source_claim","evidence":"https://github.com/alesha-pro/llm.asm/blob/094b7ad6df33294cef7c4dde42788f6a184f21ab/README.md"},
    {"source":"project:alesha-pro/llm.asm","target":"model:qwen4-35b-a3b","relation":"README 声称旗舰系统可运行该模型","status":"source_claim","evidence":"https://github.com/alesha-pro/llm.asm/blob/094b7ad6df33294cef7c4dde42788f6a184f21ab/README.md"},
    {"source":"project:alesha-pro/llm.asm","target":"capability:assembly-ai-systems","relation":"仓库包含推理、训练、裸机 OS、hypervisor 与 eBPF 等低层级 AI 工程","status":"source_claim","evidence":"https://github.com/alesha-pro/llm.asm/blob/094b7ad6df33294cef7c4dde42788f6a184f21ab/README.md"}
  ]
}
```
