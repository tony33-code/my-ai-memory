---
type: github
status: processed
created: 2026-10-07
record_kind: knowledge_card
card_id: xianyu-super-butler
subcategory: "内容运营与创作者工具"
graph_include: true
summary: >-
  闲鱼超级管家是基于 xianyu-auto-reply 二次开发的店铺自动回复与管理平台。固定 commit 的 README 自述支持 AI 议价、多账号、订单、卡券和自动发货；源码已归档，但安装说明、许可证和平台兼容性仍需核实。
key_points:
  - "固定归档 commit 为 48c73b2231d57be641641a991f843cc43f3f866f，Git 镜像约 7.62 MB，保留 116 个提交。"
  - "README 自述提供关键词/AI 议价回复、账号和订单管理、卡券及自动发货。"
  - "README 标注 MIT，但归档代码树没有 LICENSE 文件，且 README 免责声明称严禁商业用途；许可待核实。"
  - "README 的前端目录指引与固定 commit 的目录树不完全一致；没有安装或运行验证。"
repositories:
  - https://github.com/Mxucc/xianyu-super-butler
archive_manifests:
  - storage/repositories/mxucc/xianyu-super-butler/versions/48c73b2231d57be641641a991f843cc43f3f866f/manifest.json
discovery_urls:
  - https://github.com/Mxucc/xianyu-super-butler
---

# 闲鱼超级管家：自动回复与订单管理面板

## Overview

固定版本 README 将项目描述为基于 `xianyu-auto-reply` 二次开发的闲鱼店铺自动回复与管理平台，并称采用新的商务风格 UI。以下功能和运行方式均为 README 自述，未在本机安装或实际操作验证。

## Category

软件与开发工具 / 内容运营与创作者工具

## Source

- Repository: https://github.com/Mxucc/xianyu-super-butler
- Discovery URL: https://github.com/Mxucc/xianyu-super-butler
- Capture record: `tools/2026-10-07-211100-github-mxucc-xianyu-super-butler.md`
- Archived code: `storage/repositories/mxucc/xianyu-super-butler/mirror.git`
- Captured commit: `48c73b2231d57be641641a991f843cc43f3f866f`
- README: https://github.com/Mxucc/xianyu-super-butler/blob/48c73b2231d57be641641a991f843cc43f3f866f/README.md
- Archive manifest: `storage/repositories/mxucc/xianyu-super-butler/versions/48c73b2231d57be641641a991f843cc43f3f866f/manifest.json`
- Checked: 2026-10-20; manifest reports complete, no warnings, and no submodules. The mirror is 7,621,282 bytes with 116 commits; history is retained under the 100 MB policy.
- Access: 仓库和固定 commit 可读；未运行项目。

## Repository Description

README 自述的主要功能包括关键词回复、AI 智能议价、默认及商品专属回复，多账号管理，商品搜索，订单查询与刷新，卡券管理和自动/手动发货；还列出数据统计、Excel 批量导入导出及多用户权限。

README 给出的启动流程为安装 Python 依赖，在前端目录安装并构建，再运行 `python Start.py`，默认访问本机 8080 端口。README 列出的后端技术包括 FastAPI、Python 3.11+、SQLite、Playwright、WebSocket 和 Asyncio；前端包括 React 18、TypeScript、Vite、Tailwind CSS、Framer Motion 和 Zustand。

README 中的滑块成功率、并发与性能说法均为项目自述，未独立验证。

## Verified Facts

- 固定 commit 为 `48c73b2231d57be641641a991f843cc43f3f866f`。归档 manifest 标记 `complete: true`，`warnings` 和 `submodules` 均为空。
- 归档 Git 镜像占用 7,621,282 字节，包含 116 个 commit；低于 100,000,000 字节阈值，因此保留历史。
- README 提供 MIT 徽标和 MIT License 链接，但固定 commit 的根目录没有 `LICENSE` 文件；README 末尾还写有“严禁用于商业用途”的免责声明。实际许可和免责声明的法律效力待核实。
- README 的快速启动仍指向 `frontend/`；其更新日志又称当前前端目录为 `xy/`。固定 commit 的根目录包含 `frontend/` 和 `frontend_backup/`，但没有 `xy/`，因此构建说明与归档目录树不完全吻合。
- GitHub 仓库页标明该仓库 fork 自 `23Star/xianyu-super-butler`；固定 commit 的 README 也将其描述为 `xianyu-auto-reply` 的二次开发版本。

## Analysis

它可作为闲鱼店铺自动回复、订单处理与数字商品发货整合的项目案例。登录、Cookie、收件人/订单信息和自动发货涉及账号与交易数据；在审阅相关代码前，不建议导入真实账号或凭据。此判断基于 README 所述功能，尚未进行代码安全审计。

## Unknowns and Limits

- 未安装、运行或测试项目；README 中的启动步骤与前端目录状态需要先核实。
- 未审计登录与 Cookie 保存、订单数据保护、自动发货和平台接口兼容性。
- MIT 标注、缺少 LICENSE 文件及非商业用途免责声明之间的关系待核实。
- README 所称滑块处理成功率及性能数据没有独立证据。

## Relation To My Research

- 可作为平台运营自动化和 AI 回复工作流的参考案例；不是语言模型底层或机器人项目。

## Research Value and Risks

中等参考价值：功能覆盖自动回复到订单履约，适合研究平台运营流程集成。主要风险在于平台接口变化、账号风控、交易数据处理和许可边界；目前只有固定版本文档与代码归档，没有运行或安全审计结论。

## Next Action

- [ ] 如需试用，先核实实际前端构建目录，并检查登录/Cookie、数据存储、自动发货代码；仅在隔离测试账号上验证。
- [ ] 商业使用前，先确认仓库实际许可。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:mxucc/xianyu-super-butler", "label": "闲鱼超级管家", "type": "project"},
    {"id": "concept:xianyu-shop-automation", "label": "闲鱼店铺运营自动化", "type": "concept"},
    {"id": "feature:xianyu-ai-replies", "label": "关键词回复与 AI 议价", "type": "feature"},
    {"id": "feature:xianyu-order-fulfillment", "label": "订单管理与自动发货", "type": "feature"},
    {"id": "technology:fastapi-playwright", "label": "FastAPI 与 Playwright", "type": "technology"}
  ],
  "edges": [
    {"source": "project:mxucc/xianyu-super-butler", "target": "concept:xianyu-shop-automation", "relation": "README 将项目定位为闲鱼店铺自动回复与管理平台", "status": "source_claim", "evidence": "https://github.com/Mxucc/xianyu-super-butler/blob/48c73b2231d57be641641a991f843cc43f3f866f/README.md"},
    {"source": "project:mxucc/xianyu-super-butler", "target": "feature:xianyu-ai-replies", "relation": "README 自述支持关键词回复、AI 智能议价和商品专属回复", "status": "source_claim", "evidence": "https://github.com/Mxucc/xianyu-super-butler/blob/48c73b2231d57be641641a991f843cc43f3f866f/README.md"},
    {"source": "project:mxucc/xianyu-super-butler", "target": "feature:xianyu-order-fulfillment", "relation": "README 自述支持订单管理、卡券管理和自动发货", "status": "source_claim", "evidence": "https://github.com/Mxucc/xianyu-super-butler/blob/48c73b2231d57be641641a991f843cc43f3f866f/README.md"},
    {"source": "project:mxucc/xianyu-super-butler", "target": "technology:fastapi-playwright", "relation": "README 将 FastAPI 和 Playwright 列入后端技术栈", "status": "source_claim", "evidence": "https://github.com/Mxucc/xianyu-super-butler/blob/48c73b2231d57be641641a991f843cc43f3f866f/README.md"}
  ]
}
```
