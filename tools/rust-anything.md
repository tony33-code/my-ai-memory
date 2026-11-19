---
type: github
status: processed
created: 2026-11-19
record_kind: knowledge_card
card_id: rust-anything
subcategory: 开发与设计参考
graph_include: true
summary: 通过录制原程序行为并逐条回放比对，辅助把多语言应用分阶段迁移到 Rust。
key_points:
- 工具生成 Rust crate、语言桥接和回归用例；Rust 实现仍由开发者或 Agent 编写。
- 默认支持 TypeScript/JavaScript、Python、C、Go、Ruby、Java；PHP 与 C# 仍标为预览。
- 测试只能覆盖已录制行为；record 会反复执行原程序，可能重复触发文件、数据库或网络副作用。
repositories:
- https://github.com/erkamyaman/rust-anything
archive_manifests:
- storage/repositories/erkamyaman/rust-anything/versions/98adbe29003a69783c727146d0c3fe637b174102/manifest.json
discovery_urls:
- https://github.com/erkamyaman/rust-anything
---

# rust-anything

## 项目要点

rust-anything 以原程序为行为基准：先分析性能热点和迁移顺序，再运行原程序并保存返回值或异常，生成 Rust crate 与原语言调用桥接，之后将相同用例回放到 Rust 实现。用户或编码 Agent 负责编写 Rust；所有录制用例通过比对并满足 gate 后，才能逐步切换调用。CLI、HTTP 服务和库都可按这一流程迁移。

固定版本 README 声明支持 TypeScript/JavaScript、Python、C、Go、Ruby、Java；PHP 与 C# 的单元迁移仍在预览阶段。setup 可为 Claude Code、Codex、Cursor、Gemini CLI 配置 MCP 与工作流 Skill。上述均为项目文档自述。依据固定版本 [README](https://github.com/erkamyaman/rust-anything/blob/98adbe29003a69783c727146d0c3fe637b174102/README.md) 和 [工作机制说明](https://github.com/erkamyaman/rust-anything/blob/98adbe29003a69783c727146d0c3fe637b174102/docs/how-it-works.md)。

## 限制

比对结果只覆盖录制到的输入和行为。record 与 app record 会多次运行原程序；若程序写文件、访问数据库或请求网络，这些副作用会按用例重复发生。文档建议在项目副本上操作，使用测试数据库，并从环境中移除生产凭据。依据固定版本 [README 安全提示](https://github.com/erkamyaman/rust-anything/blob/98adbe29003a69783c727146d0c3fe637b174102/README.md#quick-start)。

仓库声明 [MIT 许可证](https://github.com/erkamyaman/rust-anything/blob/98adbe29003a69783c727146d0c3fe637b174102/LICENSE)。本次核对固定版本文档和代码归档，未安装或迁移真实项目。

## 来源

- Repository: https://github.com/erkamyaman/rust-anything
- Discovery URL: https://github.com/erkamyaman/rust-anything
- Capture record: tools/2026-11-18-183225.md
- Archived code: storage/repositories/erkamyaman/rust-anything/
- Commit: 98adbe29003a69783c727146d0c3fe637b174102
- Archive manifest: storage/repositories/erkamyaman/rust-anything/versions/98adbe29003a69783c727146d0c3fe637b174102/manifest.json
- Checked: 2026-11-19; README, mechanism guide and license checked

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:erkamyaman/rust-anything", "label": "rust-anything", "type": "project"},
    {"id": "language:rust", "label": "Rust", "type": "programming_language"},
    {"id": "protocol:mcp", "label": "MCP", "type": "protocol"}
  ],
  "edges": [
    {"source": "project:erkamyaman/rust-anything", "target": "language:rust", "relation": "提供逐步将原应用迁移为 Rust 的验证流程", "status": "source_claim", "evidence": "https://github.com/erkamyaman/rust-anything/blob/98adbe29003a69783c727146d0c3fe637b174102/README.md"},
    {"source": "project:erkamyaman/rust-anything", "target": "protocol:mcp", "relation": "setup 可安装 MCP 服务供编码 Agent 调用", "status": "source_claim", "evidence": "https://github.com/erkamyaman/rust-anything/blob/98adbe29003a69783c727146d0c3fe637b174102/docs/how-it-works.md"}
  ]
}
```
