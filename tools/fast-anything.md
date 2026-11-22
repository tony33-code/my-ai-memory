---
type: github
created: 2026-11-23
record_kind: knowledge_card
card_id: fast-anything
subcategory: 开发与设计参考
summary: 定位运行时热点并将可移植函数替换为 Rust 实现，先用真实调用与边界样例验证，再启用。
key_points:
- scan 排名热点，port 记录最多 500 次调用并生成单函数 Rust crate，verify 回放实测输入并补充边界用例。
- 仅在结果和异常与原实现相符、且单次调用确实更快时启用；可随时切回原函数。
- 目标是顶层、确定性且使用简单数据的函数；支持 Python、Node/TypeScript、Ruby、Java/Kotlin、Go、PHP、C/C++ 和 C#。
repositories:
- https://github.com/el4cteo/fast-anything
archive_manifests:
- storage/repositories/el4cteo/fast-anything/versions/ce0e3889e774a01412c2d181292118fb3512cdde/manifest.json
status: processed
graph_include: true
discovery_urls:
- https://github.com/EL4CTEO/fast-anything
---

# fast-anything：以测试保护的 Rust 热点替换

## 项目要点

fast-anything 面向既有应用的热点优化：`scan` 根据运行时间和可移植性排列函数；`port` 录制最多 500 次真实调用并生成一个 Rust crate 与任务说明；随后由 agent 编写替代函数。`verify` 编译并回放记录调用，同时派生 NaN、无穷值、非 ASCII、空输入和缩小输入等测试。只有返回值与错误行为符合原实现、且单次调用收益大于跨 Rust 调用成本时才允许启用；`enable`/`disable` 可切换实现。[固定版本 README](https://github.com/EL4CTEO/fast-anything/blob/ce0e3889e774a01412c2d181292118fb3512cdde/README.md)

## 使用边界

工具面向顶层、确定性且参数为数字、字符串、列表、字典或 typed array 等简单数据的函数。`scan` 会指出暂不能迁移的代码；SYCL 设备内核不迁移，启用 `-fsycl` 时仅分析 host 函数。

README 报告 Python 模糊去重示例在 i5-10500、Windows 11 上从 4.91 秒降到 42 毫秒，测试数据为 700 个名称；这是仓库示例数据，未在本机复现。

## 许可

仓库声明 MIT。

## 来源

- Repository: https://github.com/EL4CTEO/fast-anything
- Discovery URL: https://github.com/EL4CTEO/fast-anything
- Capture record: tools/2026-11-23-021519.md
- Archived code: storage/repositories/el4cteo/fast-anything/
- Commit: ce0e3889e774a01412c2d181292118fb3512cdde
- README: https://github.com/EL4CTEO/fast-anything/blob/ce0e3889e774a01412c2d181292118fb3512cdde/README.md
- Archive manifest: storage/repositories/el4cteo/fast-anything/versions/ce0e3889e774a01412c2d181292118fb3512cdde/manifest.json
- Checked: 2026-11-23; manifest complete, 130 tree paths, no submodules.

## Knowledge Graph

 ```knowledge-graph
{"nodes":[{"id":"project:el4cteo/fast-anything","label":"fast-anything","type":"project"},{"id":"capability:hotspot-profile","label":"运行时热点分析","type":"capability"},{"id":"capability:rust-port-verification","label":"Rust 替代函数回放验证","type":"capability"}],"edges":[{"source":"project:el4cteo/fast-anything","target":"capability:hotspot-profile","relation":"README 描述按耗时和可移植性扫描并排序函数","status":"source_claim","evidence":"https://github.com/EL4CTEO/fast-anything/blob/ce0e3889e774a01412c2d181292118fb3512cdde/README.md"},{"source":"project:el4cteo/fast-anything","target":"capability:rust-port-verification","relation":"README 描述回放实测调用和派生边界输入，匹配行为且更快才启用","status":"source_claim","evidence":"https://github.com/EL4CTEO/fast-anything/blob/ce0e3889e774a01412c2d181292118fb3512cdde/README.md"}]}
```
