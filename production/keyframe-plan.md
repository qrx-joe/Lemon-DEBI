# 《生爽发生》关键帧生成计划 Keyframe Plan

> 项目：LEMON REPUBLIC / 生爽发生
>
> 用途：仅用于本次比赛评审。
>
> 更新日期：2026-08-23
>
> 图像来源：Seedream（经用户确认）。真正生成前会再报预计花费并等待确认，本文件不含任何密钥或付费调用。
>
> 事实源：`storyboard/storyboard.yaml`、`production/brand.md`、`production/creative.md`、`production/color-reference.md`。
>
> 统一视觉基准见 `production/color-reference.md`；下文每条提示词默认叠加其第 4 节全局负向约束。

## 优先级与说明

- 优先镜头 = S01、S05、S07、S09（依据 V1.1 第 33 节预算优先级：Hook / 整果冷榨 / 气泡 / Reveal）。
- 每镜先做 3 个候选，人工挑选后再决定是否升级。
- 输出：16:9，目标 1920×1080，产出落入 `keyframes/`，不覆盖已有文件。
- S09 只生成 Reveal 环境并为产品预留居中空间；**产品包装用官方 PNG 后期合成，不让模型画包装/文字/Logo**。
- 提示词结构：SUBJECT + ACTION + ENVIRONMENT + CAMERA + LIGHTING + MATERIAL + STYLE + CONSTRAINTS。

---

## S01 — HOOK：一颗柠檬裂开

- 追溯：storyboard S01（纯柠檬黄空间，柠檬悬浮后表皮裂开，皮油/汁液/水滴向镜头爆发；极慢推进后骤然爆发；高 key）。
- 关键帧目标：捕捉「裂开瞬间」的静态构图，作为 image_to_video 首帧。

正向提示词：

```text
A single fresh whole lemon floating in a clean lemon-yellow space,
the peel just cracking open as citrus peel oil, juice and water droplets
burst toward the camera, extreme macro commercial beverage photography,
slow controlled push-in framing frozen at the moment of the crack,
bright high-key studio lighting, soft clean highlights,
realistic citrus peel oil and pulp, natural fluid dynamics,
clean lemon-yellow palette, high saturation, transparent and translucent,
premium contemporary product advertising
```

负向约束：见 color-reference 第 4 节（no text / no logo / no people / no package …）。

---

## S05 — Hero Shot #1：整果冷榨

- 追溯：storyboard S05（完整柠檬缓慢受压，果皮变形，皮油飞出，新鲜汁液被挤出；极微距超慢动作 push-in；高 key）。
- 关键帧目标：受压出汁的峰值构图，液体物理真实。

正向提示词：

```text
One fresh whole lemon slowly compressed by transparent premium pressure,
the peel deforming while fresh NFC lemon juice bursts outward and
microscopic citrus peel oil sprays into the air, extreme macro slow-motion
push-in, bright high-key commercial beverage lighting,
realistic fluid dynamics and realistic peel oil, clean lemon-yellow palette,
high saturation, transparent and translucent, premium product advertising
```

负向约束：同上；额外强调 no distorted fruit anatomy、no sci-fi factory。

---

## S07 — Hero Shot #2：生爽冒泡

- 追溯：storyboard S07（从一个小气泡开始，气泡越来越多，镜头跟随一个气泡高速向上，整个空间进入气泡世界；高 key 通透）。
- 关键帧目标：气泡世界成形的构图，通透自然。

正向提示词：

```text
Countless transparent bubbles rising and multiplying inside a bright
lemon-yellow translucent liquid world, camera following one bubble rushing
upward, the whole space turning into a world of clean bubbles,
macro commercial beverage photography, bright high-key lighting,
transparent bubbles with realistic refraction, natural fluid dynamics,
clean lemon-yellow palette, high saturation, premium product advertising
```

负向约束：同上；额外强调 no deformed bubbles、no cartoon style。

---

## S09 — 产品生成 / Reveal 环境

- 追溯：storyboard S09（柠檬/液体/气泡/冰高速向中央聚集，末帧为产品预留准确居中空间；first_last_frame；AI 只生成 Reveal 环境，产品后期合成）。
- 关键帧目标：向心聚合的环境帧，**中央留出干净竖向空间供后期合成 470mL 产品**。

正向提示词（仅环境，不含产品）：

```text
Lemon, transparent juice, bubbles and ice rapidly converging toward the
center of a bright lemon-yellow space, leaving a clean empty vertical space
in the center reserved for a product to be composited later,
macro commercial beverage photography, bright high-key lighting,
transparent and translucent, natural fluid dynamics, clean lemon-yellow
palette, high saturation, premium product advertising
```

负向约束：同上，并**强制** no bottle, no can, no package, no product, no label, no logo, no text
（产品由 `assets/product/cloudy-series/lemon/云雾柠檬470mL.png` 后期合成）。

---

## S02 — 微距「生」

- 追溯：storyboard S02（超级微距：柠檬表皮、油胞、果肉纤维、皮油雾、透明汁液；Macro push-in；高 key 通透）。
- 关键帧目标：极微距真实质感构图，作 image_to_video 首帧；文字「生。」后期叠加，不由模型生成。

正向提示词：

```text
Extreme super-macro of fresh lemon skin, oil glands, pulp fibers,
a fine mist of citrus peel oil and transparent juice, macro push-in framing,
bright high-key studio lighting, realistic citrus peel oil and pulp texture,
clean lemon-yellow palette, high saturation, transparent and translucent,
premium commercial beverage photography
```

负向约束：见 color-reference 第 4 节。

---

## S03 — 整果 / 鲜食级好果

- 追溯：storyboard S03（完整柠檬在透明玻璃机械结构中运动，干净通透，不做科幻工厂；缓慢跟随；高 key）。
- 关键帧目标：干净通透的高级工业设计感构图。

正向提示词：

```text
One whole fresh lemon moving inside a clean transparent glass mechanism,
high-end industrial design feel, bright airy background, slow following framing,
bright high-key studio lighting, realistic fruit texture, clean lemon-yellow
palette, high saturation, transparent and translucent, premium product advertising
```

负向约束：见 color-reference 第 4 节；额外强调 no sci-fi factory、no metal machinery。

---

## S04 — 12H 时效（数字为后期符号）

- 追溯：storyboard S04（极简数字空间，液体高速穿过透明管道；数字为视觉符号，不做真实倒计时；高 key 极简）。
- 关键帧目标：极简空间 + 透明管道液流构图。**数字「12H」为后期 Motion Graphics，不由模型生成。**

正向提示词：

```text
A minimal bright space with transparent tubes, lemon-yellow liquid rushing
through the tubes at high speed, clean high-key lighting, natural fluid dynamics,
clean lemon-yellow palette, high saturation, transparent and translucent,
premium product advertising
```

负向约束：见 color-reference 第 4 节；**强制** no text、no numbers、no clock、no countdown。

---

## S06 — 冷感（低温以画面表达，不打文字）

- 追溯：storyboard S06（黄色液体穿过透明玻璃空间，温度骤降，玻璃起雾，薄冰沿边缘形成，液体仍鲜亮；缓慢环绕；高 key + 冷调点缀）。
- 关键帧目标：冷雾/起雾/薄冰构图，液体保持鲜亮。**S06 无 Super。**

正向提示词：

```text
Lemon-yellow liquid flowing through a transparent glass space as temperature
drops, glass fogging up, thin ice forming along the edges while the liquid
stays bright and fresh, slow orbiting framing, bright high-key lighting with a
cool accent, realistic ice and condensation, clean lemon-yellow palette,
transparent and translucent, premium product advertising
```

负向约束：见 color-reference 第 4 节；不整体压暗，液体保持鲜亮。

---

## S08 — 液体建筑（抽象，不做城堡/人物）

- 追溯：storyboard S08（果汁、水、气泡、柠檬片形成抽象透明结构，高级、抽象；Orbit / Arc motion；高 key）。
- 关键帧目标：由液体构成的抽象透明结构构图。

正向提示词：

```text
Juice, water, bubbles and lemon slices forming an abstract transparent
architectural structure, elegant and abstract, orbiting arc framing,
bright high-key lighting, transparent bubbles and realistic fluid dynamics,
clean lemon-yellow palette, high saturation, premium product advertising
```

负向约束：见 color-reference 第 4 节；**强制** no people、no literal castle、no building facade。

---

## S10 / S11 — 不走 Seedream，交给 HyperFrames 合成

- S10（开瓶）、S11（Packshot）按 `brand.md` 包装规则：产品与 Logo 使用官方素材，**不让图像模型生成或重绘包装/Logo/文字**。
- 这两镜的「静态帧」在 HyperFrames Composition 中用官方产品 PNG（`assets/product/cloudy-series/lemon/云雾柠檬470mL.png`）+ 背景/阴影/冷凝水/气泡/Logo/Super 合成，不属于本文件的 Seedream 生成范围。

---

## 生成前检查清单（执行时逐条确认）

- [ ] 提示词与对应镜头 storyboard 的 visual/camera/lighting 一致。
- [ ] 已叠加 color-reference 第 4 节全局负向约束。
- [ ] S09 提示词不含任何产品/包装/文字/Logo。
- [ ] 画幅 16:9，目标 1920×1080。
- [ ] 已向用户报预计花费并获确认，未超预算上限。
- [ ] 产出写入 `keyframes/`，不覆盖已有文件。
