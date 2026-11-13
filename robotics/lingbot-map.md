---
type: github
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: lingbot-map
graph_include: true
summary: >-
  LingBot-Map 是一个从单目 RGB 视频持续重建三维场景与相机轨迹的项目，核心架构使用 Geometric Context Transformer。仓库和帖子中的速度、精度优势尚未经过独立对比验证。
key_points:
  - "目标是从普通相机视频联合推断相机轨迹、深度和场景结构。"
  - "LiDAR 精度比较目前只有用户评论，缺少测试配置和数据。"
repositories:
- https://github.com/robbyant/lingbot-map
archive_manifests:
- storage/repositories/robbyant/lingbot-map/versions/b9dd1b1de535e6d36e777fb42b8433c781bfd783/manifest.json
discovery_urls:
- https://x.com/minsi_ai/status/2108083708146471316?s=46
---

# LingBot-Map

## 项目要点

LingBot-Map 是从单目 RGB 视频连续重建场景并估计相机轨迹的模型，面向长序列视觉建图。README 描述其流式架构和内部记忆机制，项目数据应理解为模型处理视频后形成的场景几何与位姿结果，而不是单帧物体分类。

固定版本文档：[README](https://github.com/robbyant/lingbot-map/blob/b9dd1b1de535e6d36e777fb42b8433c781bfd783/README.md)。

项目报告该模型采用 feed-forward streaming 架构，重点描述 anchor context、pose-reference window 和 trajectory memory；也报告约 20 FPS、518×378 输入和超过 10,000 帧长序列的推理数据。上述性能数字是仓库自述，未在本机或独立基准中验证。README 链接到论文、项目页与模型下载页；模型文件不作为本代码快照的一部分描述。

## 核实结果

- README 及 LICENSE 标注 Apache-2.0；快照包含 1,028 个文件、约 234 MB，无 .gitmodules 或 Git LFS 指针。
- 截取的版本是 main 分支指向的 commit b9dd1b1de535e6d36e777fb42b8433c781bfd783；使用源码快照，不包含 Git 历史及其他分支。
- X 回复中一位用户称其测试精度未超过消费级 LiDAR + ARKit，并建议提供直接比较。由于没有测试配置或数据，只记录为个体异议，不作为 benchmark 结论：回复链接见 storage/posts/x-2108083708146471316/comment-context.md。

## 判断

该项目尝试从普通单目 RGB 视频持续推断三维结构与相机轨迹，属于视觉建图路线。X 帖的速度、分辨率、长序列和 benchmark 优势均应视为作者/仓库自述；需要用相同场景、指标和设备与 LiDAR 系统比较后才能判断实际精度。

## 限制

- 未安装环境、下载模型或运行 demo。
- README 的 benchmark、精度和速度未独立复核；回复里的个人测试也缺少复现细节。
- 预训练模型权重需从独立模型页获取，不包含在代码快照中。

## 相关项目

- 与机器人感知、视觉 SLAM、3D 重建及传感器融合相关。
- 对比传统 LiDAR/SLAM 时需明确场景、尺度、轨迹与精度指标。

## 来源

- Repository: https://github.com/robbyant/lingbot-map
- Discovery URL: https://x.com/minsi_ai/status/2108083708146471316?s=46
- Capture record: robotics/2026-10-08-232300-x-minsi-ai-46471316.md
- Archived code snapshot: storage/repositories/robbyant/lingbot-map/versions/b9dd1b1de535e6d36e777fb42b8433c781bfd783/source/lingbot-map-b9dd1b1de535e6d36e777fb42b8433c781bfd783
- Source ZIP: storage/repositories/robbyant/lingbot-map/versions/b9dd1b1de535e6d36e777fb42b8433c781bfd783/source.zip
- Captured commit: b9dd1b1de535e6d36e777fb42b8433c781bfd783
- Paper: https://arxiv.org/abs/2604.14141
- Checked: 2026-10-16
- Access: 固定 commit 源码快照和 README 已归档；未保存 Git 历史

## Graph Relations

```knowledge-graph
{
  "nodes": [
    {"id":"project:robbyant/lingbot-map","label":"LingBot-Map","type":"project"},
    {"id":"concept:monocular-3d-reconstruction","label":"单目流式 3D 重建","type":"concept"},
    {"id":"concept:camera-trajectory","label":"相机轨迹估计","type":"concept"},
    {"id":"hardware:consumer-lidar","label":"消费级 LiDAR","type":"hardware"}
  ],
  "edges": [
    {"source":"project:robbyant/lingbot-map","target":"concept:monocular-3d-reconstruction","relation":"从单目 RGB 流预测深度和场景","status":"source_claim","evidence":"https://github.com/robbyant/lingbot-map/blob/b9dd1b1de535e6d36e777fb42b8433c781bfd783/README.md"},
    {"source":"project:robbyant/lingbot-map","target":"concept:camera-trajectory","relation":"在流式架构中估计相机轨迹","status":"source_claim","evidence":"https://github.com/robbyant/lingbot-map/blob/b9dd1b1de535e6d36e777fb42b8433c781bfd783/README.md"},
    {"source":"project:robbyant/lingbot-map","target":"hardware:consumer-lidar","relation":"评论者建议与消费级 LiDAR/ARKit 比较","status":"analysis","evidence":"https://x.com/jayfarei/status/2108587699678720396"}
  ]
}
```
