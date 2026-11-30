---
record_kind: topic_summary
reader_include: true
checked: 2026-11-30
summary: >-
  区分视频模型少步适配、扩散推理加速、本地多模态创作工作台和网页服务封装，避免把不同层的性能与能力混为一谈。
related_cards:
  - tools/muse2api.md
  - tools/pi-h3.md
  - tools/pika-h3-flex-turbo-lora.md
  - tools/sol-engine-video-diffusion.md
  - tools/wangp.md
---

# 视频生成模型与推理工具

这组资料位于模型、推理优化和应用入口的不同层。先固定要用的基础模型与目标画幅，再决定需要少步数适配、推理加速还是创作工作台；同一速度数字不能跨模型、分辨率和硬件直接比较。

| 层次 | 资料 | 对比重点 |
| --- | --- | --- |
| 少步数模型适配 | [pi-H3](../tools/pi-h3.md)、[Pika H3 Flex Turbo LoRA](../tools/pika-h3-flex-turbo-lora.md) | 2/4/8 步变体、是否保留 VAE 解码器、画质与音频条件 |
| 扩散推理加速 | [NVIDIA Sol-Engine](../tools/sol-engine-video-diffusion.md) | 缓存、量化、融合内核和稀疏计算需按具体模型验证 |
| 本地多模态生成工作台 | [WanGP](../tools/wangp.md) | 模型、队列、插件和 API/MCP 接入由本机环境决定 |
| 第三方网页服务封装 | [Muse2API](../tools/muse2api.md) | 依赖网页能力和会话封装，不能等同官方 API 或独立模型服务 |

验证时采用同一输入、固定采样配置和多次生成，分别记录耗时、显存、音画一致性和失败率；用项目报告做候选筛选，再以目标设备实测决定部署路径。

**证据范围**　2026-11-30 核对上述五张正式卡片及固定版本说明。性能和兼容性按项目方材料归因；未在本机复跑生成或基准。
