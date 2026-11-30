---
record_kind: topic_summary
reader_include: true
checked: 2026-11-30
summary: >-
  区分 Android 静态分析、逆向资源索引、通用本地分析工具和构建物防护，帮助明确授权目标与证据边界。
related_cards:
  - tools/android-reverse-engineering-skill.md
  - tools/awesome-reverse-engineering.md
  - tools/bla.md
  - tools/rea.md
---

# 逆向分析与构建物防护

这组工具一部分用于检查自己有权分析的软件，一部分帮助按任务发现逆向资源，另有项目试图提高自动化分析构建物的成本。分析结果应保留目标版本、工具链和可复现证据；防护工具也不能被描述为加密或不可逆保护。

| 目的 | 资料 | 工作边界 |
| --- | --- | --- |
| 从 APK/XAPK/JAR/AAR 提取结构与网络 API 线索 | [Android 逆向分析 Skill](../tools/android-reverse-engineering-skill.md) | 依赖 JDK、jadx 等工具，结果仍需人工复核 |
| 按任务查找逆向工具和资料 | [Awesome Reverse Engineering](../tools/awesome-reverse-engineering.md) | 是资源索引，候选工具的状态与适用性要另行核实 |
| 本地执行多类型目标分析 | [REA](../tools/rea.md) | 引擎覆盖范围取决于目标类型和本机已安装组件 |
| 增加 AI 自动分析构建物的成本 | [BLA](../tools/bla.md) | 通过诱饵和资源预算制造歧义；不是加密，不保证阻止逆向 |

先确认目标所有权和授权范围，再固定样本哈希、工具版本与分析步骤。涉及真实发布物时，将防护效果拆成格式有效性、分析成本和对目标工具的实测结果，不把项目报告的估算视作普遍保证。

**证据范围**　2026-11-30 核对上述四张正式卡片与固定版本文档。目标支持度和防护效果均按项目证据范围说明；本机未运行这些工具。
