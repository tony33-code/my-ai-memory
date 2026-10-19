---
type: github
status: processed
created: 2026-10-07
---

# 闲鱼超级管家：自动回复与订单管理面板

## Overview

README 将项目描述为基于 xianyu-auto-reply 二次开发的闲鱼店铺管理平台，提供关键词/AI议价回复、多账号管理、商品与订单查看、卡券管理、自动及手动发货、数据统计和 Excel 导入导出。

## Category

软件与开发工具

## Source

- Project: https://github.com/Mxucc/xianyu-super-butler
- Capture record: `tools/2026-10-07-211100-github-mxucc-xianyu-super-butler.md`
- Reviewed: 2026-10-15; repository README and available project/license documentation.

## Technology

- README 技术栈为 FastAPI、Python 3.11+、SQLite、Playwright、WebSocket、Asyncio；前端为 React 18、TypeScript、Vite、Tailwind、Zustand。README 有 MIT 徽标，但仓库根目录未见 LICENSE 文件，GitHub 元数据也没有识别 SPDX 许可证，实际许可待核实。

## Architecture

- Python 服务提供网页后台和闲鱼自动化；Playwright 驱动浏览器，前端构建产物由 Start.py 服务。README 的快速启动要求安装 Python 依赖、构建前端后在本机启动。

## Relation To My Research

- 属于平台运营自动化工具；可作为 AI 自动回复和订单流程整合案例，不属于语言模型底层或机器人研究。

## Evaluation

中低。功能面广，但依赖平台网页/API、账号凭据和风控行为；README 中关于滑块成功率等数字为项目自述，未验证。没有审计代码安全、真实账号操作或平台兼容性；许可证也需进一步确认。

## Next Action

- [ ] 先审阅登录/Cookie处理、自动发货与数据存储相关代码，再考虑在隔离测试账号中运行；不要直接导入真实凭据。
