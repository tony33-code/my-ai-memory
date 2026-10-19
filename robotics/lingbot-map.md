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
  - "项目代码与论文入口已按固定 commit 归档；本机未运行项目。"
  - "LiDAR 精度比较目前只有用户评论，缺少测试配置和数据。"
repositories:
- https://github.com/robbyant/lingbot-map
archive_manifests:
- storage/repositories/robbyant/lingbot-map/versions/b9dd1b1de535e6d36e777fb42b8433c781bfd783/manifest.json
discovery_urls:
- https://x.com/minsi_ai/status/2108083708146471316?s=46
---

# LingBot-Map

## Overview

LingBot-Map 是 Robbyant 团队发布的单目 RGB 流式 3D 重建项目。它把相机轨迹、深度和场景重建放在 Geometric Context Transformer 流式架构中。

## Category

机器人 / 计算机视觉 / 3D 重建

## Source

- Repository: https://github.com/robbyant/lingbot-map
- Discovery URL: https://x.com/minsi_ai/status/2108083708146471316?s=46
- Capture record: robotics/2026-10-08-232300-x-minsi-ai-46471316.md
- Archived code snapshot: storage/repositories/robbyant/lingbot-map/versions/b9dd1b1de535e6d36e777fb42b8433c781bfd783/source/lingbot-map-b9dd1b1de535e6d36e777fb42b8433c781bfd783
- Source ZIP: storage/repositories/robbyant/lingbot-map/versions/b9dd1b1de535e6d36e777fb42b8433c781bfd783/source.zip
- Captured commit: b9dd1b1de535e6d36e777fb42b8433c781bfd783
- Paper: https://arxiv.org/abs/2604.14141
- Checked: 2026-10-16
- Access: 固定 commit 源码快照和 README 已归档；未保存 Git 历史

## Repository Description

以下是固定 commit README 的项目自述：[README](https://github.com/robbyant/lingbot-map/blob/b9dd1b1de535e6d36e777fb42b8433c781bfd783/README.md)。

README 报告该模型采用 feed-forward streaming 架构，重点描述 anchor context、pose-reference window 和 trajectory memory；也报告约 20 FPS、518×378 输入和超过 10,000 帧长序列的推理数据。上述性能数字是仓库自述，未在本机或独立基准中验证。README 链接到论文、项目页与模型下载页；模型文件不作为本代码快照的一部分描述。

## Verified Facts

- README 及 LICENSE 标注 Apache-2.0；快照包含 1,028 个文件、约 234 MB，无 .gitmodules 或 Git LFS 指针。
- 截取的版本是 main 分支指向的 commit b9dd1b1de535e6d36e777fb42b8433c781bfd783；使用源码快照，不包含 Git 历史及其他分支。
- X 回复中一位用户称其测试精度未超过消费级 LiDAR + ARKit，并建议提供直接比较。由于没有测试配置或数据，只记录为个体异议，不作为 benchmark 结论：回复链接见 storage/posts/x-2108083708146471316/comment-context.md。

## Analysis

该项目尝试从普通单目 RGB 视频持续推断三维结构与相机轨迹，属于视觉建图路线。X 帖的速度、分辨率、长序列和 benchmark 优势均应视为作者/仓库自述；需要用相同场景、指标和设备与 LiDAR 系统比较后才能判断实际精度。

## Unknowns and Limits

- 未安装环境、下载模型或运行 demo。
- README 的 benchmark、精度和速度未独立复核；回复里的个人测试也缺少复现细节。
- 归档快照没有历史、分支和标签；模型权重及其下载状态未归入代码 ZIP。

## Relation To My Research

- 与机器人感知、视觉 SLAM、3D 重建及传感器融合相关。
- 对比传统 LiDAR/SLAM 时需明确场景、尺度、轨迹与精度指标。

## Research Value and Risks

中高：README 提供项目、代码、论文和模型下载入口，可用于研究单目流式重建。性能宣传应与独立评测分开看。

## Next Action

- [ ] 如需复现，先依据论文与 README 检查硬件/模型要求，再选择一个小型公开样例运行。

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
