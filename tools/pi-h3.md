---
type: web
created: 2026-11-23
record_kind: knowledge_card
card_id: pi-h3
subcategory: AI 视频与动画制作
summary: MiniMax H3 的 2/4 步视频生成适配器；DWD 版本在最后一步直接预测像素以省去视频 VAE 解码。
key_points:
- 提供 2-step 与 4-step 的 DWD 适配器，也提供保留 VAE 解码器的对应版本；均支持文本、首帧和末帧条件。
- Diffusers 示例要求 LakonLab v0.3，并以 BF16 加载基础组件；INT8 ConvRot 版本仅面向 ComfyUI。
- 适配器为 MiniMax H3 衍生模型，页面指向 MiniMax H3 Community License Agreement。
archive_manifests:
- storage/web/web-93b803ec93617c8db5d2/647ba8122656c8c5/manifest.json
status: processed
graph_include: true
repositories: []
discovery_urls:
- https://huggingface.co/Lakonik/pi-H3
---

# pi-H3：MiniMax H3 的少步数适配器

## 模型要点

pi-H3 提供 MiniMax H3 的 2 步、4 步适配器。作者将 pi-Flow v2 少步蒸馏与 DWD（Decoding Without a Decoder）结合：DWD 版本在最后一步直接预测视频像素，跳过视频 VAE 解码；另有 2/4 步的非 DWD 版本保留 VAE 解码器。页面称这些适配器可生成带同步音频的视频，并支持文本、首帧和末帧条件；作者推荐 DWD 版本。[Hugging Face 模型卡](https://huggingface.co/Lakonik/pi-H3)

## 使用条件

Diffusers 示例要求先安装 LakonLab v0.3，并以 BF16 加载文本编码器、VAE、音频 VAE 和 transformer 组件；示例初始化 `multimodalart/MiniMax-H3-Pruned` 基础 pipeline，再加载 pi-H3 adapter。页面元数据另将 MiniMaxAI/MiniMax-H3 列为基础模型。INT8 ConvRot adapter 仅供 ComfyUI 使用。

## 许可与归档范围

模型页元数据标为 `other`；模型卡进一步说明 pi-H3 是 MiniMax H3 的衍生模型，按 [MiniMax H3 Community License Agreement](https://huggingface.co/Lakonik/pi-H3/blob/main/LICENSE.md) 分发。此次仅保存了模型页 HTML 与提取正文，没有下载模型权重或执行推理。

## 来源

- URL: https://huggingface.co/Lakonik/pi-H3
- Discovery URL: https://huggingface.co/Lakonik/pi-H3
- Capture record: tools/2026-11-23-005127.md
- Paper: https://arxiv.org/abs/2611.22287
- Code and Diffusers instructions: https://github.com/Lakonik/LakonLab/blob/main/docs/piH3.md
- Archived page: storage/web/web-93b803ec93617c8db5d2/647ba8122656c8c5/
- Archive manifest: storage/web/web-93b803ec93617c8db5d2/647ba8122656c8c5/manifest.json
- Checked: 2026-11-23; page archive complete.

## Knowledge Graph

 ```knowledge-graph
{"nodes":[{"id":"model:lakonik/pi-h3","label":"pi-H3","type":"model"},{"id":"model:minimaxai/minimax-h3","label":"MiniMax H3","type":"model"},{"id":"method:dwd","label":"Decoding Without a Decoder","type":"method"}],"edges":[{"source":"model:lakonik/pi-h3","target":"model:minimaxai/minimax-h3","relation":"模型卡将 pi-H3 描述为 MiniMax H3 的 2/4 步衍生适配器","status":"source_claim","evidence":"https://huggingface.co/Lakonik/pi-H3"},{"source":"model:lakonik/pi-h3","target":"method:dwd","relation":"DWD 适配器在最后一步直接预测像素并跳过视频 VAE 解码","status":"source_claim","evidence":"https://huggingface.co/Lakonik/pi-H3"}]}
```
