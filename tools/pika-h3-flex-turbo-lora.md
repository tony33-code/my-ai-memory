---
type: x
status: processed
created: 2026-11-01
record_kind: knowledge_card
card_id: pika-h3-flex-turbo-lora
subcategory: AI 视频与动画制作
graph_include: true
summary: Pika H3 Flex Turbo LoRA 为 MiniMax-H3 提供 2/4/8-step 变体；约 2.4× 只对应作者自报的 H200
  两步草稿测试。
key_points:
- 当前 Hugging Face 链接从 akhaliq 命名空间跳转到 Pika-Labs；X 帖所说的社区来源与当前页面归属不一致，变更时间未核实。
- 页面报告 H200 上 2-step 草稿约 2.4×、4-step 约 1.5×，8-step 约为官方 6-step 的 0.86×；均为页面作者自测。
- 0.31 GB Lite 是一个 4-step 变体；衍生权重标注 MiniMax H3 Community License Agreement。
archive_manifests:
- storage/posts/x-2116889159017320627/60b9713e5252c0bd/manifest.json
discovery_urls:
- https://x.com/servasyy_ai/status/2116889159017320627?s=12
repositories: []
---

# Pika H3 Flex Turbo LoRA

## 内容

X 帖介绍将 Pika Flex 与少步数蒸馏 LoRA 融合成标准 LoRA 的 MiniMax-H3 加速方案，列出 2、4、8 步变体及 0.31 GB Lite 档。原帖全文保存在 `storage/posts/x-2116889159017320627/60b9713e5252c0bd/content.md`；帖子本身没有附加图片或视频。

## 核实

当前 Hugging Face 页面显示作者为 Pika-Labs，且原帖所给的 `akhaliq/Pika-H3-Flex-Turbo-LoRA` 地址目前会跳转到该命名空间；页面将来源适配器归于 Pika / Mellis, Inc.。X 帖称其为社区作者 akhaliq 制作，当前页面归属与该说法不同；何时转移、此前由谁发布未核实。

当前页面列出标准 LoRA 文件，ComfyUI 使用常规 LoRA loader，不需项目自定义节点。4-step 和 8-step 文件约 3.9 GB，Lite 为特定 4-step FL2VA 版本，约 0.31 GB。页面的作者自报测试中，H200 上 2-step 草稿为约 25 秒/5 秒视频（约 2.4× 对照官方 6-step），4-step 为 40 秒（1.5×），8-step 为 70 秒（官方 6-step 对照为 60 秒）；A100 上 4-step 报告约 1.66×。这些不是独立复测；2-step 标为草稿，页面称少于约 6 步时音频会变差。

该页面注明衍生模型适用 MiniMax H3 Community License Agreement，并列出 MiniMax H3、Pika Flex、LightX2V 和 pDMD 来源。

## 限制

未下载权重、在 ComfyUI/Diffusers 运行或验证画质、音频、速度、显存和硬件兼容性。性能、融合精度与质量描述均为模型页作者报告；许可适用范围应以基模型协议为准。

## 来源

- X: https://x.com/servasyy_ai/status/2116889159017320627?s=12
- Author: huangserva / @servasyy_ai
- Capture record: `tools/2026-11-02-005139.md`
- Duplicate capture record: `tools/2026-11-04-014721.md`
- Archived post: `storage/posts/x-2116889159017320627/60b9713e5252c0bd/content.md`
- Hugging Face page: https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA
- Original linked namespace: https://huggingface.co/akhaliq/Pika-H3-Flex-Turbo-LoRA
- Checked: 2026-11-05

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id":"model:pika-h3-flex-turbo-lora","label":"Pika H3 Flex Turbo LoRA","type":"model"},
    {"id":"model:minimax-h3","label":"MiniMax-H3","type":"model"},
    {"id":"software:comfyui","label":"ComfyUI","type":"software"},
    {"id":"organization:pika-labs","label":"Pika-Labs","type":"organization"},
    {"id":"organization:lightx2v","label":"LightX2V","type":"organization"},
    {"id":"organization:pdmd-authors","label":"pDMD authors","type":"organization"}
  ],
  "edges": [
    {"source":"model:pika-h3-flex-turbo-lora","target":"model:minimax-h3","relation":"页面说明该 LoRA 面向 MiniMax-H3","status":"source_claim","evidence":"https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA"},
    {"source":"model:pika-h3-flex-turbo-lora","target":"software:comfyui","relation":"页面提供标准 ComfyUI LoRA loader 用法","status":"source_claim","evidence":"https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA"},
    {"source":"model:pika-h3-flex-turbo-lora","target":"organization:pika-labs","relation":"当前模型页作者显示为 Pika-Labs","status":"source_claim","evidence":"https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA"},
    {"source":"model:pika-h3-flex-turbo-lora","target":"organization:lightx2v","relation":"模型页列 LightX2V Turbo 适配器为融合来源之一","status":"source_claim","evidence":"https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA"},
    {"source":"model:pika-h3-flex-turbo-lora","target":"organization:pdmd-authors","relation":"模型页列 pDMD 作为两步蒸馏来源之一","status":"source_claim","evidence":"https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA"}
  ]
}
```
