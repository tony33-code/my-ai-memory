---
type: x
status: processed
created: 2026-10-16
record_kind: knowledge_card
card_id: eon-virtual-embodied-fruit-fly
graph_include: true
summary: >-
  Eon 描述将果蝇连接组神经模型接入 MuJoCo 虚拟身体，并通过低维下行信号驱动模仿学习控制器形成闭环。官方同时列出视觉影响有限等当前限制；作者报告的 91% 尚缺指标和基线定义。
key_points:
  - "神经部分基于成人果蝇连接组与 LIF 模型，身体使用 NeuroMechFly/MuJoCo。"
  - "当前控制接口经过低维神经输出和模仿学习控制器，并非完整神经系统直接驱动全身。"
  - "91% 是作者报告，现有资料不足以解释为全脑仿真准确率或意识证据。"
archive_manifests:
- storage/posts/x-2030764512488677736/c3b7c1b54dc5ac0d/manifest.json
repositories: []
discovery_urls:
- https://x.com/michaelandregg/status/2030764512488677736?s=46
---

# Eon 虚拟果蝇：连接组神经模型与 MuJoCo 身体仿真

## Source

- X: https://x.com/michaelandregg/status/2030764512488677736?s=46
- Author: Michael Andregg（@michaelandregg）
- Capture record: `papers/2026-09-12-172500-x-michaelandregg-88677736.md`
- Checked: 2026-10-16
- Access: 原帖和作者后续线程可见；长帖部分截断，评论未完整导出
- Eon follow-up: [How the Eon Team Produced a Virtual Embodied Fly](https://eon.systems/updates/embodied-brain-emulation)
- Archived post: `storage/posts/x-2030764512488677736/c3b7c1b54dc5ac0d/content.md`
- Archived HLS bundle: `storage/posts/x-2030764512488677736/c3b7c1b54dc5ac0d/media/1.zip`
- Archived author-thread image: `storage/posts/x-2030764512488677736/c3b7c1b54dc5ac0d/media/2.webp`
- Thread notes and reply URLs: `storage/posts/x-2030764512488677736/thread-context.md`

## Original Post Content

> We've uploaded a fruit fly. We took the @FlyWireNews connectome of the fruit fly brain, applied a simple neuron model (@Philip_Shiu Nature 2024) and used it to control a MuJoCo physics-simulated body, closing the loop from neural activation to action.
>
> A few things I want to say about what this means and where we're going at @eonsys. 🧵

## Verified Details

以下是 Eon 官方文章对其自有系统的描述，属于团队自述，并非本地复现或独立验证：

- Eon 将系统称为进行中的工作，目标是展示具身脑模型如何控制虚拟身体；文章说明其当前工作主要是集成既有脑模型和虚拟身体模型。
- 文章称其神经部分以成人果蝇中枢连接组为基础，使用 leaky-integrate-and-fire 模型，约含 14 万神经元和 5,000 万突触；另接入视觉通路模型。
- 身体部分使用已发表的 NeuroMechFly 虚拟果蝇模型，在 MuJoCo 中进行物理仿真；Eon 文章称该身体模型包含 87 个独立关节。
- Eon 说明身体控制目前以少量下行神经元输出作为低维控制接口，驱动经过模仿学习训练的动作控制器，并非直接模拟完整的生物运动神经层级。脑与身体每 15 ms 同步一次；文章指出该步长可能太慢，视觉激活目前也尚未显著影响行为输出。[Eon 官方说明](https://eon.systems/updates/embodied-brain-emulation)
- 作者在线程回复中称行为准确率为 91%，并列出连接图、突触计数推导权重、兴奋/抑制映射和 LIF 模型等要素。[作者回复](https://x.com/michaelandregg/status/2030764514384445874)。该数字保留为作者自述；当前材料没有给出评估集、基线或指标计算定义。
- 视频采用 X HLS 的 1280×720 画面和 128 kbps 音轨保存为可还原的本地 HLS 压缩包；另保存作者后续帖中的果蝇图。HLS 包含各自的 init 与 15 个视频/音频分片及本地播放清单。没有 ffmpeg/ffprobe，因此未做 MP4 合并或解码播放校验。

## Analysis

- **判断：** 这项演示更准确地描述为“连接组约束的神经模型接入虚拟身体和低维动作控制器”。根据 Eon 对下行神经信号与模仿控制器的说明，它不是从全脑活动直接驱动每个身体肌肉的完整生物模拟。
- **判断：** “uploaded a fruit fly”是对虚拟神经模型与身体仿真闭环的简写。作者自己也表示不知道虚拟果蝇是否有体验；现有内容不能证明其具备意识。
- 91% 是值得追踪的性能主张，但在缺少指标定义、测试行为集合和基线时，不能解释为全脑仿真精度或通用行为准确率。

## Unknowns and Limits

- 91% 准确率的计算方式、行为范围、评估集、基线和独立复现均待核实。
- 未检查原论文和数据集，也未重新运行 Eon、FlyWire 或 NeuroMechFly 模型。
- X 线程长帖有截断，普通评论没有完整导出；关键作者回复直链已列入 thread-context。
- HLS 全分片与附图已保存，但未进行视频解码或播放校验。
- X 页面显示时间为 5:56 · 2026-03-09；时区未确认。5:56 是页面时间显示，不作为视频时长记录。

## Related Projects

- [FlyWire](https://flywire.ai/)：Eon 文章引用的果蝇连接组工作。
- [NeuroMechFly](https://neuromechfly.org/)：Eon 文章所述虚拟身体模型。
- [MuJoCo](https://mujoco.org/)：Eon 文章所述物理仿真引擎。

## Relation To My Research

- 关联神经仿真、机器人身体动力学和具身智能；主要贡献是把连接组约束脑模型与虚拟身体控制接口放在一个反馈回路中讨论。

## Research Value and Risks

中高：官方后续说明同时描述了模型组成和当前限制，适合作为神经模型接入身体仿真的架构案例。91% 和“上传”表述需保留来源归属，不能当成独立性能证据或意识证据。

## Comment Context

作者的 91% 自述、运动控制限制、意识未知说明和后续文章链接见 `storage/posts/x-2030764512488677736/thread-context.md`。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id":"project:eon-virtual-embodied-fly","label":"Eon 虚拟具身果蝇演示","type":"project"},
    {"id":"concept:flywire-central-connectome","label":"FlyWire 果蝇中枢连接组模型","type":"concept"},
    {"id":"project:neuromechfly","label":"NeuroMechFly","type":"project"},
    {"id":"tool:mujoco","label":"MuJoCo","type":"tool"},
    {"id":"concept:descending-neuron-control","label":"下行神经元低维控制接口","type":"concept"},
    {"id":"metric:reported-91-percent-behavior-accuracy","label":"作者自述 91% 行为准确率","type":"metric"}
  ],
  "edges": [
    {"source":"project:eon-virtual-embodied-fly","target":"concept:flywire-central-connectome","relation":"Eon 文章称神经模型以果蝇中枢连接组为基础","status":"source_claim","evidence":"https://eon.systems/updates/embodied-brain-emulation"},
    {"source":"project:eon-virtual-embodied-fly","target":"project:neuromechfly","relation":"Eon 文章称身体部分使用 NeuroMechFly","status":"source_claim","evidence":"https://eon.systems/updates/embodied-brain-emulation"},
    {"source":"project:eon-virtual-embodied-fly","target":"tool:mujoco","relation":"Eon 文章称虚拟身体运行于 MuJoCo","status":"source_claim","evidence":"https://eon.systems/updates/embodied-brain-emulation"},
    {"source":"project:eon-virtual-embodied-fly","target":"concept:descending-neuron-control","relation":"少量下行神经元信号驱动低维控制器","status":"source_claim","evidence":"https://eon.systems/updates/embodied-brain-emulation"},
    {"source":"project:eon-virtual-embodied-fly","target":"metric:reported-91-percent-behavior-accuracy","relation":"作者在线程回复中自述行为准确率为 91%，定义待核实","status":"source_claim","evidence":"https://x.com/michaelandregg/status/2030764514384445874"}
  ]
}
```
