---
type: github
status: processed
created: 2026-11-02
record_kind: knowledge_card
card_id: android-reverse-engineering-skill
subcategory: 开发与设计参考
graph_include: true
summary: 该 Claude Code Skill 对 Android 安装包和归档库做反编译、结构分析，并提取应用使用的 HTTP API。
key_points:
- 支持 APK、XAPK、JAR、AAR；README 列出 Retrofit、OkHttp、Volley、Ktor、Apollo 等调用路径。
- 必需 JDK 17+ 与 jadx；PowerShell 脚本标记为实验性社区贡献。
- 根项目许可证为 Apache-2.0，第三方反编译器许可需分别核对。
repositories:
- https://github.com/SimoneAvogadro/android-reverse-engineering-skill
- https://github.com/simoneavogadro/android-reverse-engineering-skill
archive_manifests:
- storage/repositories/simoneavogadro/android-reverse-engineering-skill/versions/0c7cf89830993df7dfc178498f69952262808bea/manifest.json
discovery_urls:
- https://github.com/SimoneAvogadro/android-reverse-engineering-skill
---

# Android 逆向分析与 API 提取 Skill

## 项目要点

这是供 Claude Code 调用的 Android 静态分析 Skill，目的是把安装包里的代码结构和网络请求路径整理成可检查的线索。它能初步识别应用框架、网络库与混淆情况，结合 jadx 等工具查看 APK/XAPK，也接受 JAR/AAR；分析内容包括 Activity/Fragment 到网络调用的关系、URL 与 API 端点、认证头和请求签名线索，并可处理 Kotlin 名称恢复及 Retrofit、OkHttp、Volley、Ktor、Apollo 等调用方式。[README](https://github.com/SimoneAvogadro/android-reverse-engineering-skill/blob/0c7cf89830993df7dfc178498f69952262808bea/README.md)

使用时把待分析文件交给 Skill，先做结构初筛，再按需要深入反编译和追踪调用；结果是供开发者复核的代码结构与接口线索，仍需结合授权范围和实际服务行为判断。

## 限制

必需条件为 JDK 17+ 和 jadx CLI。Vineflower/Fernflower 与 dex2jar 是可选组件，依各自许可使用。README 将附带的 Windows PowerShell 脚本标记为实验性贡献，仍在稳定中。[README requirements](https://github.com/SimoneAvogadro/android-reverse-engineering-skill/blob/0c7cf89830993df7dfc178498f69952262808bea/README.md)

根项目 README 标记 Apache-2.0；此许可说明不自动覆盖随使用而来的第三方反编译器。本机没有安装该 Skill，也未用 APK 验证输出。本项目执行的是本地分析工具链，没有 README 所述的 RX 9070 推理路径。

## 来源

- Repository: https://github.com/SimoneAvogadro/android-reverse-engineering-skill
- Discovery URL: https://github.com/SimoneAvogadro/android-reverse-engineering-skill
- Capture record: tools/2026-10-30-013012.md
- Archived code: storage/repositories/simoneavogadro/android-reverse-engineering-skill/mirror.git
- Commit: 0c7cf89830993df7dfc178498f69952262808bea
- README: https://github.com/SimoneAvogadro/android-reverse-engineering-skill/blob/0c7cf89830993df7dfc178498f69952262808bea/README.md
- Archive manifest: storage/repositories/simoneavogadro/android-reverse-engineering-skill/versions/0c7cf89830993df7dfc178498f69952262808bea/manifest.json
- Checked: 2026-11-02; manifest reports complete, without warnings or submodules.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:simoneavogadro/android-reverse-engineering-skill", "label": "Android Reverse Engineering Skill", "type": "project"},
    {"id": "capability:android-package-decompilation", "label": "Android 包反编译与结构分析", "type": "capability"},
    {"id": "capability:android-api-extraction", "label": "Android HTTP API 提取", "type": "capability"},
    {"id": "runtime:java-jadx", "label": "JDK 17+ 与 jadx", "type": "runtime"},
    {"id": "license:apache-2.0", "label": "Apache-2.0", "type": "license"}
  ],
  "edges": [
    {"source": "project:simoneavogadro/android-reverse-engineering-skill", "target": "capability:android-package-decompilation", "relation": "README 列出 APK、XAPK、JAR、AAR 反编译与框架分析", "status": "source_claim", "evidence": "https://github.com/SimoneAvogadro/android-reverse-engineering-skill/blob/0c7cf89830993df7dfc178498f69952262808bea/README.md"},
    {"source": "project:simoneavogadro/android-reverse-engineering-skill", "target": "capability:android-api-extraction", "relation": "README 列出常见网络框架端点、认证与调用链提取", "status": "source_claim", "evidence": "https://github.com/SimoneAvogadro/android-reverse-engineering-skill/blob/0c7cf89830993df7dfc178498f69952262808bea/README.md"},
    {"source": "project:simoneavogadro/android-reverse-engineering-skill", "target": "runtime:java-jadx", "relation": "README 将 JDK 17+ 与 jadx CLI 列为必需项", "status": "source_claim", "evidence": "https://github.com/SimoneAvogadro/android-reverse-engineering-skill/blob/0c7cf89830993df7dfc178498f69952262808bea/README.md"},
    {"source": "project:simoneavogadro/android-reverse-engineering-skill", "target": "license:apache-2.0", "relation": "固定版本 README 标记根项目为 Apache-2.0", "status": "source_claim", "evidence": "https://github.com/SimoneAvogadro/android-reverse-engineering-skill/blob/0c7cf89830993df7dfc178498f69952262808bea/README.md"}
  ]
}
```
