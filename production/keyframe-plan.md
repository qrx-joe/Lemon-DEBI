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

## 生成前检查清单（执行时逐条确认）

- [ ] 提示词与对应镜头 storyboard 的 visual/camera/lighting 一致。
- [ ] 已叠加 color-reference 第 4 节全局负向约束。
- [ ] S09 提示词不含任何产品/包装/文字/Logo。
- [ ] 画幅 16:9，目标 1920×1080。
- [ ] 已向用户报预计花费并获确认，未超预算上限。
- [ ] 产出写入 `keyframes/`，不覆盖已有文件。
