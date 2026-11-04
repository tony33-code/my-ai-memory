---
type: github
status: processed
created: 2026-11-05
record_kind: knowledge_card
card_id: camera-to-blender
subcategory: 视觉设计与图片生成
graph_include: true
summary: camera-to-blender 将手机照片经可选 Gemini 抠图和必需的 Tripo3D 建模，转发到 Blender 导入。
key_points:
- 需要 Tripo API 密钥；Gemini 背景移除可选，未配置时会原样传递图片。
- README 用 0.0.0.0 启动服务并以 ngrok 暴露手机访问；固定提交的 relay API 未见鉴权。
- 本次未提供 API 密钥或运行端到端生成，模型质量与服务安全配置未实测。
repositories:
- https://github.com/ahujasid/camera-to-blender
archive_manifests:
- storage/repositories/ahujasid/camera-to-blender/versions/dee5daedaa6f9bd8f4453ada860fac7fe71d1585/manifest.json
discovery_urls:
- https://github.com/ahujasid/camera-to-blender
---

# Camera to Blender：照片生成并导入 3D 模型

## 项目要点

固定版本 README 描述的流程是从手机拍摄或上传对象照片，调用 Tripo3D 生成模型，再把模型链接经中继服务发送给已连接的 Blender 插件导入。Gemini 背景移除是可选步骤；没有 Gemini API 密钥时，服务会直接把原图传下去。Tripo3D API 是生成 3D 模型的必需服务。项目列出 Python 3.10、Blender 3.0 和手机端 HTTPS 访问需求；示例使用 ngrok 建立公网 HTTPS 地址。

## 限制与部署风险

固定提交的 `relay_server.py` 中，`/relay` 接口接收目标与模型 URL 后发送给相应 WebSocket 客户端，未见请求认证；README 的示例将服务绑定到 `0.0.0.0` 并通过 ngrok 暴露。基于这两点，直接公开该示例服务可能允许未授权请求向已连接客户端转发数据；公开部署前应添加访问控制并限制暴露面。这是对示例代码的静态观察，本次未启动服务或做安全测试。

照片处理和模型生成依赖 Gemini（可选）与 Tripo3D（必需）第三方 API；模型质量、费用和服务可用性不在本地归档验证范围内。

## 许可

README 声明 MIT 许可。

## 来源

- Repository: https://github.com/ahujasid/camera-to-blender
- Discovery URL: https://github.com/ahujasid/camera-to-blender
- Capture record: `tools/2026-11-03-172351.md`
- Archived code: `storage/repositories/ahujasid/camera-to-blender/mirror.git`
- Commit: `dee5daedaa6f9bd8f4453ada860fac7fe71d1585`
- README: https://github.com/ahujasid/camera-to-blender/blob/dee5daedaa6f9bd8f4453ada860fac7fe71d1585/README.md
- Relay implementation: https://github.com/ahujasid/camera-to-blender/blob/dee5daedaa6f9bd8f4453ada860fac7fe71d1585/relay_server.py
- Archive manifest: `storage/repositories/ahujasid/camera-to-blender/versions/dee5daedaa6f9bd8f4453ada860fac7fe71d1585/manifest.json`
- Checked: 2026-11-05; manifest reports a complete fixed-commit archive.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:ahujasid/camera-to-blender","label":"Camera to Blender","type":"project"},{"id":"service:tripo3d","label":"Tripo3D","type":"service"},{"id":"software:blender","label":"Blender","type":"software"},{"id":"risk:unauthenticated-relay","label":"未鉴权中继接口","type":"risk"}],"edges":[{"source":"project:ahujasid/camera-to-blender","target":"service:tripo3d","relation":"README 将 Tripo3D API 用于照片到 3D 模型生成","status":"source_claim","evidence":"https://github.com/ahujasid/camera-to-blender/blob/dee5daedaa6f9bd8f4453ada860fac7fe71d1585/README.md"},{"source":"project:ahujasid/camera-to-blender","target":"software:blender","relation":"README 描述将生成的模型转发并导入 Blender","status":"source_claim","evidence":"https://github.com/ahujasid/camera-to-blender/blob/dee5daedaa6f9bd8f4453ada860fac7fe71d1585/README.md"},{"source":"project:ahujasid/camera-to-blender","target":"risk:unauthenticated-relay","relation":"relay_server.py 的 relay 路由未见认证逻辑，README 示例建议向外网暴露服务","status":"analysis","evidence":"https://github.com/ahujasid/camera-to-blender/blob/dee5daedaa6f9bd8f4453ada860fac7fe71d1585/relay_server.py"}]}
```
