---
type: x
status: processed
created: 2026-10-15
record_kind: knowledge_card
card_id: rea
subcategory: 开发与设计参考
graph_include: true
summary: REA 是供智能体与 CLI 使用的逆向分析工具集；目标支持度取决于目标类型和本机安装的分析引擎。
key_points:
- README 列出原生程序、JavaScript/Electron、.NET、Android、网站、固件、GPU 代码对象、模型文件等分析入口。
- 项目要求 Node.js 22.23.4+、24.22.1+ 或 26.12.1+；原生深度分析还需匹配 Hopper、Ghidra、IDA 或 Kuna。
- REA 作者代码标为 MIT；第三方材料和商用分析工具各有许可，需单独核对。
repositories:
- https://github.com/morluto/rea
archive_manifests:
- storage/repositories/morluto/rea/versions/0beedcd712e39a7d93e4558ee56fd596eaa22838/manifest.json
discovery_urls:
- https://x.com/qwerty__cs/status/2110345831635452411?s=12
- https://x.com/mingzi206/status/2117212594947715415?s=12
---

# REA

## 项目要点

REA 通过 MCP 和命令行提供逆向分析工作流，覆盖多种二进制、应用与运行时资料。README 称分析在本机进行，结果应附证据及限制；静态 JavaScript/Electron 与 .NET 检查不需要原生分析引擎。目标类型和支持条件见[固定版本 README](https://github.com/morluto/rea/blob/0beedcd712e39a7d93e4558ee56fd596eaa22838/README.md)。

## 环境与限制

README 要求 Node.js 22.23.4+、24.22.1+ 或 26.12.1+，并需 npm。原生深度分析依目标依赖 Hopper、Ghidra、IDA 或 Kuna；部分格式另需对应工具或主机环境。功能声明来自项目文档，本机未安装或测试 REA，也未验证各目标的兼容性。

REA-authored code is MIT licensed. Third-party code and data retain their own licenses; commercial tools such as IDA Pro, Hopper, and JEB must be independently and lawfully licensed. The project describes its intended use as analysis of software the user owns or is authorized to examine.

## 来源

- Repository: https://github.com/morluto/rea
- Discovery URLs: https://x.com/qwerty__cs/status/2110345831635452411?s=12; https://x.com/mingzi206/status/2117212594947715415?s=12
- Capture records: `tools/2026-10-15-132457.md`; `tools/2026-11-03-091152.md`
- Captured commit: `0beedcd712e39a7d93e4558ee56fd596eaa22838`
- README: https://github.com/morluto/rea/blob/0beedcd712e39a7d93e4558ee56fd596eaa22838/README.md
- Archive manifest: `storage/repositories/morluto/rea/versions/0beedcd712e39a7d93e4558ee56fd596eaa22838/manifest.json`
- Checked: 2026-11-06; manifest reports a complete archive and five fixed-commit submodules. The mirror exceeded 100 MB, so only the latest archived commit is retained.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:morluto/rea","label":"REA","type":"project"},{"id":"protocol:mcp","label":"MCP","type":"protocol"},{"id":"topic:software-reverse-engineering","label":"软件逆向工程","type":"topic"}],"edges":[{"source":"project:morluto/rea","target":"protocol:mcp","relation":"README 描述通过 MCP 提供逆向分析工具","status":"source_claim","evidence":"https://github.com/morluto/rea/blob/0beedcd712e39a7d93e4558ee56fd596eaa22838/README.md"},{"source":"project:morluto/rea","target":"topic:software-reverse-engineering","relation":"README 将项目定位为多类目标的逆向分析工具","status":"source_claim","evidence":"https://github.com/morluto/rea/blob/0beedcd712e39a7d93e4558ee56fd596eaa22838/README.md"}]}
```
