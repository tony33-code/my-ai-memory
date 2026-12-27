---
type: github
status: processed
created: 2026-12-28
record_kind: knowledge_card
card_id: nanolize-code2video-rally
subcategory: AI 视频与动画制作
graph_include: true
summary: Nano Code2Video 的 Rally 示例用 Python 和 Blender 构建 40 秒越野驾驶镜头，展示车辆运动、挡风玻璃水流与三种天气的渲染流程。
key_points:
- 同一套车辆和相机运动可输出雨天、阴天和晴天版本，项目提供场景构建、调色、声音与编码脚本。
- 场景复现需要 Linux、Python 3.11、Blender 4.5.17 LTS 和带指定编码支持的 FFmpeg；渲染可选 CUDA、OptiX 或 CPU。
repositories:
- https://github.com/nvlabs/nanolize
archive_manifests:
- storage/repositories/nvlabs/nanolize/versions/ff9a1ca50273cda7c2cd9499046545676a711e18/manifest.json
discovery_urls:
- https://github.com/NVlabs/nanolize/tree/code2video-rally
---

# Nano Code2Video Rally：程序化越野驾驶镜头

## 项目要点

固定分支的 README 展示用 Nano Code2Video harness 生成 Python 场景代码，再以 Blender Cycles 渲染的越野驾驶片段。项目报告三个天气版本均为 40 秒、24 fps、960 帧、3840 × 2160。车辆模拟以 480 Hz 采样四轮接地，运动传递到座椅和相机；水流脚本使用车辆速度、雨滴与雨刷事件生成挡风玻璃效果。[主说明](https://github.com/nvlabs/nanolize/blob/ff9a1ca50273cda7c2cd9499046545676a711e18/README.md) [场景说明](https://github.com/nvlabs/nanolize/blob/ff9a1ca50273cda7c2cd9499046545676a711e18/scene/README.md) [水流说明](https://github.com/nvlabs/nanolize/blob/ff9a1ca50273cda7c2cd9499046545676a711e18/water/README.md)

仓库的 `rally.py` 入口组织素材校验、模拟、场景构建、检查、逐帧渲染、调色、声音、编码与成片校验。可以先检查文件和曝光轨迹，再渲染少量帧。另有独立的线框和剖面视角，覆盖车架、悬挂、拨片换挡及雨刷。[切面流程](https://github.com/nvlabs/nanolize/blob/ff9a1ca50273cda7c2cd9499046545676a711e18/clay/README.md)

## 限制与许可

复现需准备 Linux、Python 3.11、Blender 4.5.17 LTS 和 FFmpeg。素材准备会另行下载模型、贴图和字体，完整渲染需要较多磁盘空间；不同硬件与降噪版本可能改变像素。项目称代码采用 Apache-2.0，外部模型和贴图来自 Poly Haven、ambientCG 的 CC0 素材，字体采用 SIL OFL，使用时保留各自许可。此次核对文档和代码树，未运行渲染。[素材与许可说明](https://github.com/nvlabs/nanolize/blob/ff9a1ca50273cda7c2cd9499046545676a711e18/scene/README.md)

## 来源

- Repository: https://github.com/nvlabs/nanolize
- Discovery URL: https://github.com/NVlabs/nanolize/tree/code2video-rally
- Capture record: `tools/2026-12-26-085140.md`
- Archived code: `storage/repositories/nvlabs/nanolize/`
- Commit: `ff9a1ca50273cda7c2cd9499046545676a711e18`
- Checked: 2026-12-28；122 个树条目，无子模块或 LFS 指针，固定版本浅快照完整。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id":"project:nanolize-code2video-rally","label":"Nano Code2Video Rally","type":"project"},
    {"id":"software:blender","label":"Blender","type":"software"},
    {"id":"concept:procedural-vehicle-simulation","label":"程序化车辆模拟","type":"concept"},
    {"id":"concept:code-to-video","label":"代码生成视频","type":"concept"}
  ],
  "edges": [
    {"source":"project:nanolize-code2video-rally","target":"software:blender","relation":"使用 Blender Cycles 构建与渲染驾驶场景","status":"source_claim","evidence":"https://github.com/nvlabs/nanolize/blob/ff9a1ca50273cda7c2cd9499046545676a711e18/README.md"},
    {"source":"project:nanolize-code2video-rally","target":"concept:procedural-vehicle-simulation","relation":"按四轮接地采样生成车辆和相机运动轨迹","status":"source_claim","evidence":"https://github.com/nvlabs/nanolize/blob/ff9a1ca50273cda7c2cd9499046545676a711e18/scene/README.md"},
    {"source":"project:nanolize-code2video-rally","target":"concept:code-to-video","relation":"项目称使用 Nano Code2Video harness 编写场景代码","status":"source_claim","evidence":"https://github.com/nvlabs/nanolize/blob/ff9a1ca50273cda7c2cd9499046545676a711e18/README.md"}
  ]
}
```
