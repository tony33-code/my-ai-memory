---
type: github
status: processed
created: 2026-10-07
record_kind: knowledge_card
card_id: xianyu-super-butler
subcategory: "内容运营与创作者工具"
graph_include: true
summary: "闲鱼超级管家基于 xianyu-auto-reply，提供多账号运营和自动发货工具；安装目录说明与代码树不完全一致，许可和商业使用限制待核实。"
key_points:
- "功能包括关键词回复、AI 议价、账号/订单管理、卡券及自动发货。"
- "代码树没有 LICENSE 文件；README 标注 MIT，但免责声明称严禁商业用途，使用前需核实许可。"
repositories:
  - https://github.com/Mxucc/xianyu-super-butler
archive_manifests:
  - storage/repositories/mxucc/xianyu-super-butler/versions/48c73b2231d57be641641a991f843cc43f3f866f/manifest.json
discovery_urls:
  - https://github.com/Mxucc/xianyu-super-butler
---

# 闲鱼超级管家：自动回复与订单管理面板

## 项目要点

闲鱼超级管家是面向闲鱼卖家的客服与订单操作面板，把自动回复、议价、多账号、商品查询、卡券和发货等流程集中到一个界面。使用者配置账号和回复规则后，可查看消息与订单并选择自动或手动处理；实际运行还依赖项目所用的浏览器自动化和本地服务。

主要功能包括关键词回复、AI 智能议价、默认及商品专属回复，多账号管理，商品搜索，订单查询与刷新，卡券管理和自动/手动发货；还列出数据统计、Excel 批量导入导出及多用户权限。

项目公布的启动流程为安装 Python 依赖，在前端目录安装并构建，再运行 `python Start.py`，默认访问本机 8080 端口。后端使用 FastAPI、Python 3.11+、SQLite、Playwright、WebSocket 和 Asyncio；前端使用 React 18、TypeScript、Vite、Tailwind CSS、Framer Motion 和 Zustand。

项目的滑块成功率、并发与性能说法均为项目自述，未独立验证。

## 核实结果


- README 提供 MIT 徽标和 MIT License 链接，但固定 commit 的根目录没有 `LICENSE` 文件；README 末尾还写有“严禁用于商业用途”的免责声明。实际许可和免责声明的法律效力待核实。
- README 的快速启动仍指向 `frontend/`；其更新日志又称当前前端目录为 `xy/`。固定 commit 的根目录包含 `frontend/` 和 `frontend_backup/`，但没有 `xy/`，因此构建说明与归档目录树不完全吻合。
- GitHub 仓库页标明该仓库 fork 自 `23Star/xianyu-super-butler`；固定 commit 的 README 也将其描述为 `xianyu-auto-reply` 的二次开发版本。

## 判断

它可作为闲鱼店铺自动回复、订单处理与数字商品发货整合的项目案例。登录、Cookie、收件人/订单信息和自动发货涉及账号与交易数据；在审阅相关代码前，不建议导入真实账号或凭据。此判断基于 README 所述功能，尚未进行代码安全审计。

## 限制

- 未安装、运行或测试项目；项目的启动步骤与前端目录状态需要先核实。
- 未审计登录与 Cookie 保存、订单数据保护、自动发货和平台接口兼容性。
- MIT 标注、缺少 LICENSE 文件及非商业用途免责声明之间的关系待核实。
- README 所称滑块处理成功率及性能数据没有独立证据。

## 相关项目

- 可作为平台运营自动化和 AI 回复工作流的参考案例；不是语言模型底层或机器人项目。

## 来源

- Repository: https://github.com/Mxucc/xianyu-super-butler
- Discovery URL: https://github.com/Mxucc/xianyu-super-butler
- Capture record: `tools/2026-10-07-211100-github-mxucc-xianyu-super-butler.md`
- Archived code: `storage/repositories/mxucc/xianyu-super-butler/mirror.git`
- Captured commit: `48c73b2231d57be641641a991f843cc43f3f866f`
- README: https://github.com/Mxucc/xianyu-super-butler/blob/48c73b2231d57be641641a991f843cc43f3f866f/README.md
- Archive manifest: `storage/repositories/mxucc/xianyu-super-butler/versions/48c73b2231d57be641641a991f843cc43f3f866f/manifest.json`
- Checked: 2026-10-20; manifest reports complete, no warnings, and no submodules. The mirror is 7,621,282 bytes with 116 commits; history is retained under the 100 MB policy.
- Access: 仓库和固定 commit 可读；未运行项目。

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
