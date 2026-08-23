# 《生爽发生》统一视觉基准 Color / Light / Material Reference

> 项目：LEMON REPUBLIC / 生爽发生
>
> 用途：仅用于本次比赛评审。
>
> 更新日期：2026-08-23
>
> 作用：所有关键帧提示词（见 `production/keyframe-plan.md`）统一引用本文件，保证 11 镜像同一个世界。
>
> 事实源：`production/brand.md`、`production/creative.md`、`docs/brief/`。精确品牌色仍为 `UNKNOWN`，本文件只写方向，不虚构 HEX / RGB / CMYK。

## 1. 颜色方向（方向，非精确值）

- 主色：柠檬黄为主，明亮、高饱和、干净通透。（来源：`BRIEF` / `USER_APPROVAL`）
- 辅助：透明感为核心——玻璃、水、气泡的通透质地，而非厚重不透明背景。
- 冷调点缀：仅在 S06 冷感镜头以冷雾、薄冰、玻璃起雾做局部冷调，液体仍保持鲜亮，不整体压暗。
- 禁止：电影暗光、暗调低饱和、脏乱杂色背景、卡通配色。（来源：`brand.md` 视觉禁区）
- 精确品牌色：`UNKNOWN`，Packshot 前由品牌方提供，届时以真实色值覆盖本方向描述。

英文提示词统一颜色短语（供复用）：

```text
clean lemon-yellow palette, high saturation, transparent and translucent,
bright airy background, premium beverage color grading
```

## 2. 光线方向

- 商业高 key 布光：明亮、通透、干净，突出气泡与液体的通透质感。
- 全片光线一致：不允许某镜突然变电影暗光或强阴影。（来源：V1.1 第 16 节连续性）
- Packshot（S11）：明亮干净柠檬黄背景 + 柔和产品光，保证产品与真实柠檬清晰。

英文提示词统一光线短语：

```text
bright high-key studio lighting, soft clean highlights,
premium commercial beverage photography lighting, no dark cinematic shadows
```

## 3. 材质方向

- 柠檬：真实果皮油胞、果肉纤维、皮油雾，解剖结构可信，不做超现实变形。
- 液体：真实流体物理，NFC 果汁的自然黏度与飞溅，不做油腻或塑料感。
- 气泡：通透、自然上升，不突然形变。
- 玻璃/冰：干净通透的高级工业设计感，不做科幻工厂、不做金属机械冷感。

英文提示词统一材质短语：

```text
realistic citrus peel oil and pulp, natural fluid dynamics,
transparent bubbles, clean premium glass, realistic ice and condensation
```

## 4. 全局负向约束（所有关键帧默认带上）

```text
no text, no letters, no numbers, no logo, no watermark,
no people, no hands, no distorted fruit anatomy, no extra objects,
no dark cinematic lighting, no cartoon or 3D-toy style,
no sci-fi factory, no literal castle, no dirty cluttered background
```

## 5. 画幅与产品规则

- 画幅：16:9，目标 1920×1080（来源：`USER_APPROVAL`）。
- S01–S08：不出现任何产品包装。
- S09–S11：产品与 Logo 使用官方素材后期合成，**不让图像模型生成或重绘包装、Logo、任何文字**。（来源：`brand.md` 包装规则）
