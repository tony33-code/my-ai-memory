---
record_kind: topic_summary
reader_include: true
checked: 2026-11-30
summary: >-
  对比两种以原程序行为为基准的代码迁移与热点优化流程，突出录制、回放、门槛和分阶段切换。
related_cards:
  - tools/fast-anything.md
  - tools/rust-anything.md
---

# 代码迁移与热点优化

这两张卡都把原程序行为作为替换基准：先找需要优化或迁移的部分，再对同一批输入比较新旧实现。Rust 代码生成本身不是正确性证明；逐步切换前应让真实调用和边界样例通过行为门槛。

- [rust-anything](../tools/rust-anything.md)侧重跨语言迁移：录制原程序返回值/异常，生成 Rust crate 与调用桥接，再回放相同案例；只有通过 gate 后才逐步切换。
- [fast-anything](../tools/fast-anything.md)侧重识别运行时热点，把可移植函数替换为 Rust 实现；先用真实调用和边界样例保护，再启用替换。

落地时记录基线版本、代表性输入、异常行为、性能指标和回滚方式。先优化能独立验证的窄函数，再评估端到端收益；迁移覆盖率和微基准变快都不自动意味着整个应用更快或兼容。

**证据范围**　2026-11-30 核对两张正式卡片及固定版本 README。工具流程来自项目文档；本机未运行代码迁移或性能基准。
