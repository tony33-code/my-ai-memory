---
type: web
status: processed
created: 2026-06-03
---

# 可拆卸 eSIM 卡与 OpenEUICC / EasyEUICC

## Overview

Inbox 保存的卖家消息称，其白卡可通过安卓应用写入境外运营商 eSIM 套餐、保存多个 profile 并放入普通 SIM 卡槽使用。这些是卖家对其特定硬件的描述，尚未确认卡片型号、容量、运营商条件或设备兼容性。OpenEUICC 官方资料确认的是 Android LPA 软件及其对不同 eUICC 的访问方式，不为这张未注明型号的卡背书。

## Category

软件与开发工具

## Source

- Official project: https://openeuicc.com/
- Official compatibility FAQ: https://easyeuicc.org/en/faq/
- Official read-only source mirror: https://github.com/estkme-group/openeuicc
- Seller tutorial saved in Inbox (not accessible during review): https://kcnmpmk4n875.feishu.cn/file/EY4QbB0uRoUBz2xsp9Wc0wbenyv
- Capture record: `tools/2026-06-03-155000-web-esim-openeuicc.md`
- Reviewed: 2026-10-15; repository README and available project/license documentation.

## Technology

- OpenEUICC 官方网站说明：特权版可作为系统应用；EasyEUICC 是无系统特权方案，仅管理明确允许其访问的兼容可拆卸 eSIM 芯片。官方 FAQ 说明 EasyEUICC 需 Android 9/API 28+、设备 OMAPI/卡槽支持和兼容卡；配置 profile 需要运营商提供的二维码或 activation code。

## Architecture

- OpenEUICC 与 EasyEUICC 的权限/卡片支持不同：官方只读镜像的 README 说明 OpenEUICC 特权版可访问内部 eSIM，EasyEUICC 无法管理手机内置 eSIM，且可拆卸卡需满足相应 ARA-M allowlist 条件。官方 FAQ 还说明 profile 下载、启用和运营商服务由卡片、设备与运营商共同决定。

## Relation To My Research

- 属于 Android eSIM 配置和可拆卸 eUICC 兼容性知识；今后判断某张“白卡”时，应先拿到确切型号和官方兼容证据，而不是只看销售描述。

## Evaluation

中。官方资料能核实软件能力边界，但原 Feishu 教程无法访问，Gitea releases 页被访问保护拦截；Inbox 中所说的 OpenEUICC 1.61 是否仍是最新版本未核实。卖家所称“可写几十个套餐/不限次写卡/境外套餐均可”均保持待核实。EasyEUICC 官方还明确不销售硬件、不授权品牌借用其名称；profile 二维码常为单次使用，删卡前应先确认运营商规则。

## Next Action

- [ ] 补充卡片品牌/型号、手机型号与 Android 版本、运营商和套餐二维码来源；逐项核对 EasyEUICC-compatible card 列表、设备 OMAPI 可访问槽和当前官方应用下载渠道。
