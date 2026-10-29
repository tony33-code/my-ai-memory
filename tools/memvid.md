---
type: github
status: processed
created: 2026-10-28
record_kind: knowledge_card
card_id: memvid
subcategory: AI 视频与动画制作
graph_include: true
summary: 把 AI 记忆数据、向量和检索结构打包进单文件的本地记忆库，并提供多语言 SDK。
key_points:
- README 描述 Smart Frames 为带时间戳、校验值和元数据的追加式记忆单元。
- 项目宣称可离线、无服务器运行；性能和准确率数据均为仓库自述，未独立验证。
- 仓库列出 Rust、Python 和 Node.js SDK，以及命令行工具。
repositories:
- https://github.com/memvid/memvid
archive_manifests:
- storage/repositories/memvid/memvid/versions/e6bd9f7b9c38cd8d5370fa0fc936ac1dcd751813/manifest.json
discovery_urls:
- https://github.com/memvid/memvid
---

# Memvid：单文件 AI 记忆层

## Overview

固定版本 README 将 Memvid 描述为面向 Agent 的可携带记忆层，把内容、嵌入、搜索结构和元数据封装在一个文件中，作为不依赖服务器的记忆存储方案。README 将 Smart Frames 描述为带时间戳、校验值和基本元数据的不可变记忆单元。

## Category

LLM / Agent 记忆与检索工具

## Source

- Repository: https://github.com/memvid/memvid
- Discovery URL: https://github.com/memvid/memvid
- Capture record: tools/2026-10-28-132354.md
- Archived code: storage/repositories/memvid/memvid/mirror.git
- Captured commit: e6bd9f7b9c38cd8d5370fa0fc936ac1dcd751813
- README: https://github.com/memvid/memvid/blob/e6bd9f7b9c38cd8d5370fa0fc936ac1dcd751813/README.md
- Checked: 2026-10-28; manifest 标记 complete，无警告、子模块
- Access: 固定 commit 和多语言 README 已归档；未安装或运行 SDK

## Repository Description

README 自述 Smart Frames 支持追加写入、查询历史状态和时间线检查；项目还介绍 Living Memory Engine、.mv2 Capsule Context、时间回溯调试和压缩选择机制。README 列出 Rust core、Python SDK、Node.js SDK 和 CLI 安装入口。

README 将应用场景列为长周期 Agent、知识库、离线系统、代码理解、客户支持和个人知识管理等。它还展示 LoCoMo 等基准结果，并使用“准确率、时延、吞吐量”作宣传性比较。

## Verified Facts

- 固定 commit 为 e6bd9f7b9c38cd8d5370fa0fc936ac1dcd751813；归档 manifest 标记 complete，无警告和子模块。
- 根 README 列有 memvid-core、memvid-sdk、@memvid/sdk 和 memvid-cli 等软件包入口。
- README 声称数据可在单文件中保存，并宣传基准性能和记忆质量；本次没有独立复现实验或检查论文与基准设置。

## Analysis

单文件封装可能降低本地记忆数据的部署和携带成本，并便于按时间检查记忆状态。实际适用性取决于检索质量、写入并发、索引升级、文件规模和故障恢复；README 的营销性基准数据不能替代独立比较。

## Unknowns and Limits

- 未安装 SDK、运行示例或检查数据文件兼容性。
- 未验证离线能力、单文件可靠性、并发行为或大数据集性能。
- README 中的准确率、时延和吞吐量数字均未独立复测。

## Relation To My Research

- 与本仓库的 LightRAG/本地知识记忆设计相关，可比较文件式封装与图谱/向量服务架构。

## Research Value and Risks

中高参考价值：适合考察可携带的本地记忆存储和时间线式状态管理。选型前应检查数据格式、写入恢复策略、隐私边界和可复现评测。

## Next Action

- [ ] 如需比较，先审阅固定版本的数据格式和检索实现，再用相同数据集对照现有检索流程。

## Knowledge Graph

~~~knowledge-graph
{
  "nodes": [
    {"id": "project:memvid/memvid", "label": "Memvid", "type": "project"},
    {"id": "concept:single-file-memory", "label": "单文件 AI 记忆存储", "type": "concept"},
    {"id": "concept:smart-frames", "label": "Smart Frames", "type": "data_structure"},
    {"id": "topic:agent-memory", "label": "Agent 长期记忆", "type": "topic"}
  ],
  "edges": [
    {"source": "project:memvid/memvid", "target": "concept:single-file-memory", "relation": "README 将其定位为单文件记忆层", "status": "source_claim", "evidence": "https://github.com/memvid/memvid/blob/e6bd9f7b9c38cd8d5370fa0fc936ac1dcd751813/README.md"},
    {"source": "project:memvid/memvid", "target": "concept:smart-frames", "relation": "README 描述其记忆存储单元", "status": "source_claim", "evidence": "https://github.com/memvid/memvid/blob/e6bd9f7b9c38cd8d5370fa0fc936ac1dcd751813/README.md"},
    {"source": "project:memvid/memvid", "target": "topic:agent-memory", "relation": "README 将其定位为 Agent 持久记忆方案", "status": "source_claim", "evidence": "https://github.com/memvid/memvid/blob/e6bd9f7b9c38cd8d5370fa0fc936ac1dcd751813/README.md"}
  ]
}
~~~
