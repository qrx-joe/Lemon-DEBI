# Product Film Studio × 柠檬共和国
## AI 商业广告视频完整制作方案与可复用 Agent 工作流

> 版本：V1.1（加入 HyperFrames Composition / Rendering Layer）  
> 日期：2026-08-21  
> 首个真实项目：德必黑客松赛道三「柠檬共和国-轻卡柠檬饮料系列」  
> 技术主线：Claude CLI + ZCode + Codex + Python CLI + Seedance 2.0 API + HyperFrames + FFmpeg  
> 目标：先交付一条专业、完整、有记忆点的商业广告，同时沉淀一套以后换产品也能复用的 AI 视频生产工作流。

---

# 0. 先理解我们到底在做什么

你不是在“让 AI 随便生成几个视频，然后剪起来”。

一条专业广告，本质上是一套完整的视听设计系统：

**品牌目标 → 创意概念 → 脚本 → 分镜 → 关键帧 → 镜头生成 → 转场 → 剪辑 → 音乐 → 音效 → 配音 → 字幕/包装 → 调色 → 品牌校验 → 最终导出**

AI 只是把其中原来由摄影棚、3D、后期团队完成的一部分，替换成生成模型。

因此我们的目标不是：

> 学会某一个 Seedance Prompt。

而是：

> 建立一个能够稳定地产生“可剪辑镜头”的 AI Commercial Production Pipeline。

这套系统先服务于「柠檬共和国」，以后可以继续用于咖啡、香水、护肤品、耳机、鞋、手机、饮料等商业产品。

---

# 1. 本次比赛项目的核心目标

根据赛道 Brief，柠檬共和国的核心不是“甜甜的柠檬汽水”，而是：

- 新一代果汁气泡
- 初榨 NFC 生柠檬原汁
- 整果出汁 / 整果冷压
- 鲜食级好果
- 12 小时榨汁
- 低温工艺
- 无添加
- “生爽”
- 天然、真实、未经雕琢、有生命力
- 视觉上强调柠檬黄、透明气泡、干净、明亮、高饱和
- 前几秒必须抓人

因此第一条广告不建议拍成人物剧情片。

主策略：

# 「产品就是主角」

最终建议片名：

# LEMON REPUBLIC / 生爽发生

形式：

> 45–60 秒无人物或极少人物、几乎无对白的 Product Hero Film。

五个核心视觉元素：

**柠檬 / 果汁 / 冰冷感 / 气泡 / 产品包装**

目标不是解释“它好喝”，而是让观众在视觉和声音上产生“现在就想喝一口”的身体反应。

---

# 2. 一条专业广告视频通常包含什么

## 2.1 Creative Brief｜创意简报

这是所有工作的源头。

必须明确：

- 品牌是谁
- 产品是什么
- 核心卖点
- 目标受众
- 希望观众看完记住什么
- 希望观众产生什么感觉
- 视觉禁区
- 品牌颜色
- Logo 使用规范
- 时长
- 画幅
- 交付格式

本项目可以压缩成一句话：

> 用一场充满柠檬、汁液、冰感和气泡的高感官视觉体验，让观众记住「柠檬共和国 = 新一代、生爽、真实的果汁气泡」。

---

## 2.2 Concept｜创意概念

Concept 不是“画面好看”。

它回答：

> 这支广告最独特的一个想法是什么？

本项目的核心 Concept：

> **“生爽”不是一个形容词，而是一场从一颗真实柠檬开始的能量爆发。**

所有镜头都围绕一个过程：

```text
完整柠檬
↓
破裂
↓
皮油 / 果汁
↓
整果冷压
↓
低温锁鲜
↓
气泡形成
↓
液体能量聚合
↓
最终凝结为产品
```

这比“每个镜头都很漂亮但彼此无关系”专业得多。

---

## 2.3 Script｜脚本

广告脚本包含：

- 时间
- 画面
- 画面文字
- 配音
- 音乐
- 音效
- 转场

即使没有人物对白，也仍然需要脚本。

---

## 2.4 Storyboard｜分镜

Storyboard 可以理解为：

> 在真正生成视频之前，把整支广告逐镜头画出来。

例如：

```text
S01
一颗柠檬悬浮
↓

S02
微距皮油喷出
↓

S03
整个柠檬被冷压
↓

S04
透明果汁高速流动
```

每一个镜头都应该提前知道：

- 拍什么
- 镜头多长
- 镜头怎么动
- 从哪里开始
- 从哪里结束
- 怎么进入下一镜
- 用什么模型生成

---

## 2.5 Shot｜镜头

一个 Shot 是一次连续的镜头。

例如：

> 镜头从柠檬表皮极近距离向前推进，柠檬突然破裂，汁液与皮油向镜头飞来。

这就是一个 Shot。

专业 AI 视频制作中，**不要尝试一次生成完整 60 秒广告。**

应该：

```text
60 秒广告
=
8–12 个独立 Shot
```

每个 Shot 约 3–8 秒。

最后在剪辑软件里组合。

---

# 3. 什么是关键帧

这里有两个容易混淆的概念。

## 3.1 视频动画意义上的 Keyframe

传统后期软件里的关键帧，例如：

```text
0 秒：Logo 位置 X=100
3 秒：Logo 位置 X=500
```

软件自动计算中间运动。

这个主要用于后期剪辑和动画。

---

## 3.2 AI 视频制作里的“关键帧图”

我们更常说的是：

> 先生成一张非常准确的静态图片，再让视频模型把它动起来。

例如：

```text
文生图 / 图生图
↓
S03_keyframe.png
↓
Seedance 图生视频
↓
S03.mp4
```

它最大的价值是：

**控制画面。**

单纯文生视频：

```text
文字
↓
AI 猜画面
```

容易漂。

关键帧工作流：

```text
文字
↓
先确定静态构图
↓
你人工确认
↓
再让它运动
```

稳定得多。

所以本项目会大量使用：

# Image → Video

而不是全部 Text → Video。

---

# 4. AI 视频制作里你需要知道的模型类型

## 4.1 LLM｜语言模型

代表角色：

- Claude
- Codex
- ZCode Agent 背后的模型

它们不负责最终视频画面。

负责：

- 理解 Brief
- 写创意
- 写分镜
- 写 Prompt
- 组织文件
- 调 API
- 检查错误
- 决定哪些镜头重做

本项目：

```text
Claude CLI
=
主导演 / Orchestrator
```

---

## 4.2 Text-to-Image｜文生图

输入：

```text
文字 Prompt
```

输出：

```text
图片
```

用途：

- Moodboard
- 美术探索
- 广告关键帧
- 背景
- 概念设计

例如：

> 一个极度微距的柠檬表面，商业饮料广告摄影，高饱和柠檬黄，冷凝水……

生成：

```text
S01_keyframe.png
```

它特别适合“先找到画面”。

---

## 4.3 Image-to-Image｜图生图

输入：

```text
已有图片
+
修改指令
```

输出：

```text
修改后的图片
```

用途：

- 保持构图修改风格
- 保持柠檬形状调整灯光
- 修改背景
- 增加冰块、气泡
- 做不同视觉版本

例如：

```text
当前关键帧
↓
“保持构图，把背景改成透明玻璃空间”
↓
新关键帧
```

---

## 4.4 Inpainting｜局部重绘

只修改图片的一块区域。

例如：

- 去掉错误物体
- 修一块液体
- 修产品附近背景
- 去掉 AI 自动生成的乱码文字

对于产品广告非常实用。

---

## 4.5 Text-to-Video｜文生视频

输入：

```text
Prompt
```

输出：

```text
视频
```

适合：

- 抽象镜头
- 世界观建立
- 无需精确构图的运动
- 液体 / 气泡 / 环境镜头

缺点：

> 可控性最低。

本项目不会把它作为唯一方式。

---

## 4.6 Image-to-Video｜图生视频

输入：

```text
一张关键帧
+
运动描述
```

输出：

```text
视频
```

这是本项目最核心的方式。

例如：

```text
S05_keyframe.png
+
“camera slowly pushes forward while the juice bursts outward”
↓
Seedance
↓
S05.mp4
```

优势：

- 构图可控
- 色彩稳定
- 风格稳定
- 更容易保证连续镜头一致性

---

## 4.7 First + Last Frame｜首尾帧生成

输入：

```text
开始画面
+
结束画面
```

让模型生成中间过程。

例如：

```text
首帧：
完整柠檬

末帧：
柠檬化为黄色液体旋涡
```

非常适合：

- Morph
- 产品 Reveal
- 转场
- 物体变化
- 世界变化

Seedance 2.0 系列官方当前支持首帧和首尾帧等视频生成方式。

---

## 4.8 Multi-reference｜多模态参考

Seedance 2.0 官方当前支持文本、图片、视频、音频等多模态输入和参考。

这意味着未来可以使用：

```text
参考图 A
=
色彩

参考图 B
=
材质

参考视频
=
镜头运动

音频
=
节奏 / 声音参考
```

不过实际项目不要一开始同时堆十个 reference。

原则：

> 一个镜头只给模型它真正需要理解的信息。

---

## 4.9 Video-to-Video｜视频转视频 / 视频编辑

输入已有视频：

```text
reference.mp4
```

再改变：

- 风格
- 材质
- 环境
- 某个元素
- 扩展视频

适合后期阶段，而不是第一版主工作流。

---

## 4.10 Upscale / Enhancement｜放大增强

最后用于：

- 提升分辨率
- 去噪
- 提高清晰度

注意：

> Upscale 不能把一个生成失败的镜头救回来。

物理错误、构图错误、产品错误应该重生成。

---

# 5. 本项目模型分工

推荐：

| 工作 | 模型类别 | 第一阶段 |
|---|---|---|
| 理解 Brief | LLM | Claude CLI |
| 分镜 | LLM | Claude |
| Prompt | LLM | Claude |
| Moodboard | 图像生成 | 任一可靠图像模型 |
| 关键帧 | Text-to-Image | 图像模型 |
| 修改关键帧 | Image-to-Image | 图像模型 |
| 主要视频 | Image-to-Video | Seedance 2.0 |
| 抽象镜头 | Text-to-Video | Seedance 2.0 |
| 转场 | First/Last Frame | Seedance 2.0 |
| 视频分析 | Video Understanding | 第二阶段接入 |
| Animatic / 时间轴预演 | Composition | HyperFrames |
| Motion Graphics / 字幕 / Logo | Composition | HyperFrames + HTML/CSS/GSAP |
| 粗剪 / 自动合成 | Composition + 编码 | HyperFrames（底层结合 FFmpeg） |
| 最终精修 | 人工 | CapCut / DaVinci 等 |
| 产品 Logo / 文字 | 官方素材 + HyperFrames 后期 | 不交给生成模型 |

---

# 6. 为什么产品包装不能主要靠 AI 生成

这是整个项目非常重要的一条规则。

AI 可以生成：

- 柠檬
- 水
- 冰
- 气泡
- 城市
- 抽象空间
- 光线
- 液体
- 粒子

AI 不应该负责最终准确生成：

- 中文产品名称
- Logo
- 包装小字
- 配料文字
- 法规文字
- 精确品牌图形

因为生成模型仍可能产生：

- 乱码
- 字形错误
- Logo 变形
- 产品比例变化
- 包装内容漂移

所以：

```text
AI 场景
+
官方产品 PNG / 实拍 / 3D
+
后期合成
```

才是商业广告更可靠的方式。

---

# 7. 最终广告方案

# 《LEMON REPUBLIC：生爽发生》

目标时长：

**约 52–58 秒**

画幅：

**16:9**

目标输出：

**1920×1080 或以上**

整体风格：

- Lemon Yellow
- Transparent
- Fresh
- Cold
- High-key
- Macro
- Premium
- Energetic
- Minimal

视觉关键词：

> commercial beverage photography, macro liquid physics, transparent bubbles, citrus peel oil, crisp condensation, premium high-key lighting, lemon yellow, clean glass environment

---

# 8. 完整分镜

## S01｜0–4 秒
### HOOK：一颗柠檬裂开

画面：

纯黄色空间。

一颗完整柠檬悬浮。

镜头极慢推进。

突然：

**CRACK**

表皮裂开。

皮油、汁液、水滴向镜头爆发。

目的：

> 三秒内抓住观众。

推荐：

**关键帧 + Image-to-Video**

声音：

- 极短静默
- 果皮裂开声
- 低频冲击
- 第一拍音乐进入

转场：

液体飞向镜头，直接覆盖画面。

---

## S02｜4–9 秒
### 微距：真实的“生”

镜头进入超级微距。

看到：

- 柠檬表皮
- 油胞
- 果肉纤维
- 皮油雾
- 透明汁液

字幕：

# 生。

不解释。

模型：

**Image-to-Video**

镜头：

Macro push-in。

---

## S03｜9–14 秒
### 整果

完整柠檬在透明玻璃机械结构中运动。

不要科幻工厂。

应该：

> 干净、通透、接近高级工业设计。

字幕：

**鲜食级好果**

转场：

柠檬滚动进入下一画面。

使用 Match Cut。

---

## S04｜14–19 秒
### 12H

镜头进入极简数字空间。

12:00

↓

11:59

↓

液体高速穿过透明管道。

不要真的做倒计时 12 小时。

这是视觉符号。

字幕：

**12H 鲜榨**

模型：

T2V 或 I2V。

转场：

数字 12 的圆弧变成气泡。

---

## S05｜19–25 秒
### 整果冷压

本片关键 Hero Shot #1。

完整柠檬受到缓慢压力。

果皮变形。

皮油飞出。

新鲜汁液被挤出。

镜头超慢动作。

字幕：

**整果冷压**

这是最值得花 API 预算的镜头之一。

建议：

关键帧先做到满意。

再 I2V。

至少生成 4–6 个候选。

---

## S06｜25–30 秒
### 低温锁鲜

黄色液体穿过透明玻璃空间。

温度骤降。

玻璃起雾。

薄冰沿边缘形成。

但液体仍然非常鲜亮。

字幕：

**低温锁鲜**

声音：

- Ice crack
- 冷气 hiss
- 高频玻璃声

---

## S07｜30–36 秒
### 气泡诞生

开始只有一个小气泡。

然后：

```text
1
2
10
100
1000
```

越来越多。

镜头跟着一个气泡高速向上。

最后整个空间进入气泡世界。

字幕：

# 生爽冒泡

本片 Hero Shot #2。

---

## S08｜36–42 秒
### 液体建筑

果汁、水、气泡、柠檬片形成一座抽象透明结构。

可以理解为：

> “柠檬共和国”本身不是一座城市，而是一种由液体构成的视觉共和国。

不要人物。

不要 literal 城堡。

应该高级、抽象。

镜头：

Orbit / Arc motion。

---

## S09｜42–47 秒
### 产品生成

前面所有元素：

```text
柠檬
液体
气泡
冰
```

高速向画面中央聚集。

这里使用首尾帧：

首帧：

液体旋涡。

末帧：

为产品出现预留准确空间。

注意：

> AI 只生成 Reveal 环境。

真正产品包装后期合成。

---

## S10｜47–52 秒
### 开瓶 / 生爽释放

真实产品或准确 3D / 官方素材。

开瓶瞬间：

**PSSHHHH**

大量冷凝气体与细小气泡。

镜头迅速靠近。

可以实拍最好。

没有实拍条件：

AI 环境 + 官方产品素材 + 后期效果。

---

## S11｜52–58 秒
### Packshot

完全安静下来。

产品居中。

背景：

明亮、干净的柠檬黄色。

旁边：

- 一个真实柠檬
- 少量透明气泡
- 水珠

字幕依次出现：

> 新一代果汁气泡

> 生爽冒泡

最后：

**柠檬共和国**

声音：

音乐收束。

最后一个极细微气泡：

**pop**

结束。

---

# 9. 为什么不能每个镜头都用炫酷转场

专业广告的转场不是“让观众发现我们会转场”。

它应该服务于视觉逻辑。

本项目只需要五种：

## Hard Cut
直接切。

适合：

节奏强烈的位置。

---

## Match Cut
用相似形状衔接。

例如：

```text
柠檬
↓
黄色圆形
↓
气泡
```

这是最推荐的。

---

## Liquid Wipe
液体覆盖镜头。

从液体中进入下一个世界。

---

## Object Pass
一个物体从镜头前经过遮挡画面。

下一镜从遮挡中出现。

---

## Morph Transition
物体发生连续变化。

例如：

```text
柠檬
↓
汁液
↓
气泡
```

适合首尾帧模型。

原则：

> 转场最多让观众感觉“爽”，不要让观众想到“这是一个转场特效”。

---

# 10. 音乐、音效和配音怎么理解

很多新人会把声音理解成：

> “最后随便加首 BGM。”

实际上商业广告的质感，有时一半来自声音。

---

# 11. Background Music｜背景音乐

本片建议：

**118–124 BPM 左右**

感觉：

- Fresh
- Crisp
- Modern
- Electronic
- Percussive
- Minimal
- Premium

不要：

- 过于可爱的尤克里里
- 过度热血 EDM
- 流行歌式强人声
- 复杂歌词

因为视觉才是主角。

音乐结构：

```text
0–3s
近乎安静

3–15s
Beat 建立

15–30s
节奏增加

30–45s
进入高潮

45–52s
最大冲击

52–58s
突然收束
```

---

# 12. Sound Design｜音效

本片必须单独制作音效层。

至少需要：

```text
lemon_crack.wav
peel_oil_spray.wav
juice_splash.wav
liquid_flow.wav
cold_hiss.wav
ice_crack.wav
bubble_rise.wav
bubble_pop.wav
bottle_open.wav
impact.wav
whoosh.wav
```

关键：

> 音效必须和画面动作同步。

开瓶画面如果声音晚了 0.3 秒，质感立刻下降。

---

# 13. Voice Over｜配音

这支片不需要大量旁白。

原因：

> 我们的策略是让“产品感官”讲话。

推荐最多一句：

> **“新一代果汁气泡，柠檬共和国。生爽冒泡。”**

甚至可以完全无旁白。

只有：

```text
视觉
+
字幕
+
音乐
+
音效
```

很多高级产品广告就是这么工作的。

---

# 14. Super｜广告画面文字

广告里出现的大字通常叫：

> Super / Supers

例如：

```text
生。

12H 鲜榨

整果冷压

低温锁鲜

生爽冒泡
```

这些文字：

**全部后期添加。**

不要让视频模型生成。

---

# 15. Colour Grading｜调色

即使 AI 每个镜头都很好看，也可能：

```text
S01 偏黄
S02 偏绿
S03 偏橙
S04 偏白
```

剪起来就像五个不同品牌。

最终必须统一：

- 黄色 Hue
- 对比度
- 黑位
- 高光
- 饱和度
- 白平衡

建议建立一张：

```text
color_reference.png
```

所有生成 Prompt 都引用相同的颜色描述。

最终剪辑统一微调。

---

# 16. 专业 AI 视频真正重要的是“连续性”

必须检查：

## Visual Continuity
画面语言是否一致。

## Object Continuity
柠檬大小、材质有没有突然变化。

## Motion Continuity
上一个镜头向右运动，下一个最好延续运动方向。

## Color Continuity
黄色是否稳定。

## Lighting Continuity
商业高亮摄影不能突然变电影暗光。

## Brand Continuity
产品和 Logo 必须完全一致。

---

# 17. 项目应该怎么搭

建议根目录：

```text
product-film-studio/
│
├── README.md
├── CLAUDE.md
├── AGENTS.md
├── .env
├── .env.example
├── .gitignore
├── pyproject.toml
│
├── src/
│   └── product_film/
│       ├── cli.py
│       ├── config.py
│       ├── models.py
│       │
│       ├── providers/
│       │   ├── base.py
│       │   ├── seedance.py
│       │   ├── runway.py
│       │   └── veo.py
│       │
│       ├── generation/
│       │   ├── submit.py
│       │   ├── poll.py
│       │   ├── download.py
│       │   └── retry.py
│       │
│       ├── review/
│       │   └── reviewer.py
│       │
│       ├── editing/
│       │   └── ffmpeg.py
│       │
│       └── storage/
│           └── jobs.py
│
├── projects/
│   └── lemon-republic/
│       ├── project.yaml
│       ├── brand.md
│       ├── creative.md
│       ├── storyboard.yaml
│       │
│       ├── assets/
│       │   ├── official/
│       │   ├── product/
│       │   ├── logo/
│       │   ├── reference/
│       │   └── audio/
│       │
│       ├── keyframes/
│       ├── prompts/
│       ├── generations/
│       ├── selected/
│       ├── roughcuts/
│       └── final/
│
└── tests/
```

---

# 18. 为什么这样分目录

## assets/
所有输入素材。

## keyframes/
经过人工确认的静态关键帧。

## generations/
AI 原始结果。

绝对不要覆盖。

例如：

```text
S05/
├── v001.mp4
├── v002.mp4
├── v003.mp4
└── manifest.json
```

## selected/
人工选中的镜头。

## roughcuts/
自动生成的粗剪。

## final/
最终交付。

这样未来不会发生：

> “昨天那个特别好的版本到底去哪了？”

这是 AI 视频制作里异常常见的一种人类悲剧。

---

# 19. Python 环境

推荐：

```text
Python 3.11 / 3.12
```

环境管理任选：

```text
uv
```

或：

```text
python -m venv
```

建议依赖：

```text
httpx
pydantic
pydantic-settings
typer
rich
pyyaml
python-dotenv
tenacity
```

用途：

- httpx：调用 API
- Pydantic：定义 Shot / Job 数据结构
- Typer：CLI
- Rich：终端状态
- YAML：Storyboard
- dotenv：环境变量
- Tenacity：重试

SQLite 直接使用 Python 内置 sqlite3 即可。

不要第一版就接 PostgreSQL。

---

# 20. FFmpeg

本机必须安装 FFmpeg。

它负责：

- 拼接镜头
- 转码
- 调整分辨率
- 音频混合
- 字幕
- 基础转场
- 输出 rough cut

最终精修仍建议进入：

- CapCut
- DaVinci Resolve
- Premiere

任意一个你顺手的工具。

FFmpeg 的定位：

> 自动剪出“能看”的第一版。

而不是替代所有人工剪辑。

---

# 21. API Key 配置

`.env`

```env
SEEDANCE_API_KEY=your_key_here

# 第二阶段再加
GEMINI_API_KEY=
RUNWAY_API_KEY=
GOOGLE_API_KEY=
```

`.env.example`

```env
SEEDANCE_API_KEY=
GEMINI_API_KEY=
RUNWAY_API_KEY=
GOOGLE_API_KEY=
```

`.gitignore`

```gitignore
.env
.venv/
__pycache__/
*.pyc

projects/*/generations/
projects/*/roughcuts/

.DS_Store
```

永远不要：

```text
把 API Key 写进 CLAUDE.md
把 API Key 写进 AGENTS.md
把 API Key 放进 prompt
把 API Key commit 到 GitHub
```

---

# 22. Seedance 2.0 当前官方接入

截至 2026-08-21，BytePlus ModelArk 官方文档列出的 Seedance 2.0 系列包括：

```text
dreamina-seedance-2-0-260128

dreamina-seedance-2-0-fast-260128

dreamina-seedance-2-0-mini-260615
```

官方教程要求：

1. BytePlus 账号
2. 创建 API Key
3. 开通对应模型 / 资源包
4. 使用 ModelArk SDK 或 Video Generation API

Seedance 2.0 系列当前官方能力包括：

- 文生视频
- 首帧图生视频
- 首尾帧
- 图片参考
- 多模态参考
- 视频生成
- 视频编辑
- 视频扩展
- 文本 / 图片 / 视频 / 音频输入

具体请求字段必须以你实际使用的 BytePlus / 火山引擎账户控制台和当前 API Reference 为准，不要根据第三方教程硬编码。

---

# 23. Provider Adapter

不要把整个项目写死成 Seedance。

定义：

```python
class VideoProvider:
    def submit(self, request):
        ...

    def status(self, job_id):
        ...

    def download(self, job_id):
        ...
```

Seedance 实现：

```text
SeedanceProvider
```

未来：

```text
RunwayProvider
VeoProvider
HailuoProvider
```

Claude 只知道：

```text
generate_shot()
```

不需要知道不同厂商 API 的细节。

---

# 24. 为什么视频 API 一定要有 Job 系统

视频不是普通文本 API。

一般工作模式：

```text
submit
↓
job_id
↓
QUEUED
↓
RUNNING
↓
SUCCEEDED
↓
download
```

或者：

```text
FAILED
```

因此必须保存：

```text
job_id
shot_id
provider
model
prompt
created_at
status
cost
output_path
error
```

SQLite 就足够。

---

# 25. Shot Schema

这是整套工作流最重要的数据结构。

示例：

```yaml
id: S05

name: whole-fruit-cold-press

duration: 6

purpose:
  "表现整果冷压与真实新鲜"

generation:
  mode: image_to_video

visual:
  subject: "one fresh whole lemon"
  environment: "transparent premium studio"
  action: >
    the whole lemon is slowly compressed,
    fresh juice bursts outward,
    microscopic citrus peel oil sprays into the air
  camera: "extreme macro slow push-in"
  lighting: "bright premium high-key beverage photography"

style:
  keywords:
    - clean
    - lemon yellow
    - transparent
    - fresh
    - premium
    - high saturation

references:
  first_frame: "keyframes/S05.png"

provider:
  preferred: seedance
  fallback: []

generation_settings:
  variants: 4

acceptance:
  - "lemon anatomy remains plausible"
  - "liquid physics looks realistic"
  - "no random text"
  - "clean commercial lighting"
  - "no product package generated by AI"

transition:
  in: "match-cut"
  out: "liquid-wipe"

audio:
  sfx:
    - "juice_splash"
    - "peel_oil_spray"
```

以后所有 Agent 都读取这份结构。

---

# 26. Claude CLI 在项目里的角色

Claude 是：

# Creative Director + Orchestrator

`CLAUDE.md` 建议写：

```markdown
# Role

You are the creative director and production orchestrator
for Product Film Studio.

# Priorities

1. Preserve the approved brand brief.
2. Work shot-by-shot.
3. Never overwrite previous generations.
4. Prefer reference-image-to-video for controlled commercial shots.
5. Never ask video models to generate final brand logos or packaging text.
6. Before regenerating a shot, explain what failed and what is changing.
7. Keep prompts versioned.
8. Do not change provider infrastructure unless explicitly requested.

# Workflow

brief
→ storyboard
→ keyframe
→ generation
→ review
→ select
→ assemble

# Definition of done

A shot is done only when:
- output file exists
- metadata is recorded
- acceptance criteria are checked
- selected version is explicitly recorded
```

以后你直接对 Claude 说：

> 根据 storyboard 生成 S05 的四个版本，只修改液体运动，不改变当前构图。

---

# 27. Codex 在项目里的角色

Codex 不负责决定创意。

`AGENTS.md`：

```markdown
# Role

You are the pipeline engineer for Product Film Studio.

# Responsibilities

- API adapters
- CLI implementation
- retries
- job polling
- storage
- tests
- FFmpeg
- bug fixes

# Boundaries

Do not:
- rewrite approved creative concepts
- modify storyboard content unless requested
- change unrelated files
- silently refactor working modules

Every change must be:
- scoped
- testable
- reversible
```

非常适合让 Codex 做：

> Seedance 请求偶发 429，请增加指数退避，最多重试 3 次，并写测试。

---

# 28. ZCode 的角色

ZCode：

# Production Workspace

主要用于：

- 看项目文件
- 修改 YAML
- 查看生成结果
- 查看 diff
- 管理 MCP
- 日常操作
- 以后产品化 Plugin

ZCode 当前官方支持：

- stdio MCP
- HTTP MCP
- SSE MCP
- Workspace / User scope
- 从 Claude Code 和 Codex CLI 导入 MCP 配置

因此第三阶段可以把 Product Film Studio 封装成 MCP，再同时给三种 Agent 使用。

但第一阶段不要急着做。

---

# 29. CLI 第一版

理想命令：

```bash
studio project info

studio storyboard validate

studio shot show S05

studio generate S05

studio generate S05 --variants 4

studio status

studio retry S05

studio select S05 v003

studio assemble

studio export
```

这是未来 Agent 真正调用的接口。

---

# 30. 我们什么时候需要 MCP

不要一开始写 MCP。

V0：

```text
Claude
↓
Bash
↓
studio CLI
↓
Seedance
```

跑通以后：

```text
generate_shot
review_shot
select_shot
assemble_video
```

稳定了，再包装成 MCP。

最终：

```text
                Product Film MCP
                       │
        ┌──────────────┼──────────────┐
        ▼              ▼              ▼
    Claude CLI       ZCode          Codex
```

这才是正确顺序。

---


# 31. HyperFrames｜加入可编程 Composition / Rendering Layer

从 V1.1 开始，建议把 HyperFrames 纳入 Product Film Studio 的正式架构。

这里说的是 HeyGen 团队开源的 **HyperFrames（heygen-com/hyperframes）**，不是同名商业 SaaS。

它的定位不是视频生成模型，而是：

> **给 Claude / Codex 这类 Coding Agent 使用的可编程剪辑台 + Motion Graphics 引擎 + 视频渲染层。**

它解决的恰好是 Seedance 不应该承担的那部分工作：

```text
准确 Logo
准确中文
准确产品 PNG
精确字幕位置
稳定 Packshot
时间轴
转场
GSAP 动画
BGM / SFX / VO 编排
可重复渲染
```

因此两者的关系应该理解为：

```text
Seedance
=
摄影棚 / 生成镜头

HyperFrames
=
剪辑台 + Motion Design + Composition + Render
```

## 31.1 为什么它对商业广告特别有价值

视频模型非常擅长液体、柠檬、冰、气泡、超现实空间、镜头运动、光影与质感，但非常不适合承担品牌 Logo、中文产品名、包装小字、精准字幕、产品比例、固定版式和精确 timing。

因此推荐：

```text
AI 生成场景 / 背景 / 液体 / 镜头
+
官方产品 PNG / SVG / Logo
+
HyperFrames
+
HTML / CSS / GSAP
=
最终稳定的商业广告画面
```

最终 Packshot 尤其适合 HyperFrames。产品、Logo 和所有文字都使用官方真实素材，不让生成模型猜。

## 31.2 HyperFrames 在本项目里的职责

| 环节 | 适合程度 | 用途 |
|---|---:|---|
| Creative Concept | 不负责 | Claude 负责 |
| Storyboard | 辅助 | 将 storyboard 转成时间轴 |
| Keyframe 生成 | 不负责 | 图像模型负责 |
| 文生/图生视频 | 不负责 | Seedance 负责 |
| Animatic | ★★★★★ | 静态关键帧按时间拼接 |
| 视频镜头组装 | ★★★★★ | 按 Shot Timeline 组合 |
| Motion Graphics | ★★★★★ | HTML/CSS/GSAP |
| 字幕 / Super | ★★★★★ | 精确文字与动画 |
| Logo / 产品 PNG | ★★★★★ | 使用真实 SVG/PNG |
| BGM / SFX / VO | ★★★★★ | 时间轴编排 |
| Packshot | ★★★★★ | 稳定的最终品牌镜头 |
| 非生成式转场 | ★★★★☆ | 可控且低成本 |
| 最终 Render | ★★★★★ | 可重复、确定性输出 |

## 31.3 新的完整架构

```text
                        USER
                          │
                          ▼
                    Claude CLI
                  Creative Director
                          │
                          ▼
                Product Film Studio
                          │
        ┌─────────────────┼─────────────────┐
        ▼                 ▼                 ▼
   Storyboard         Keyframes       Video Generation
        │                 │                 │
        │            Image Models      Seedance 2.0
        │                 │                 │
        └─────────────────┼─────────────────┘
                          ▼
                        Assets
                          │
                          ▼
                  ┌──────────────┐
                  │ HyperFrames  │
                  │ Composition  │
                  └──────┬───────┘
                         │
          ┌──────────────┼──────────────┐
          ▼              ▼              ▼
      Generated        Brand           Audio
        Video          Assets        BGM/SFX/VO
          │              │              │
          └──────────────┼──────────────┘
                         ▼
                  HTML / CSS / GSAP
                         │
                         ▼
                   Preview / Animatic
                         │
                         ▼
                       Render
                         │
                         ▼
                   Final Polishing
```

## 31.4 为什么特别适合 Claude CLI / Codex

HyperFrames 把视频工程表达成 HTML、CSS、JavaScript、Timeline 和 Assets，这些正是 Claude CLI、Codex 擅长修改的内容。

以后可以直接对 Claude 说：

> 把最终 Packshot 的产品上移 40px；Logo 晚 0.4 秒出现；“生爽冒泡”改成 12 帧淡入；最后一个 bubble pop 与音乐结束对齐。

Claude 修改 Composition 即可，而不需要重新生成整条视频。

## 31.5 安装与运行环境

建议项目同时具备：

```text
Python 3.11 / 3.12
Node.js 22+
FFmpeg
```

Python 负责 Seedance API、任务系统、Provider Adapter、下载和生成历史；Node / HyperFrames 负责 Composition、Timeline、HTML/CSS/GSAP、Preview 和 Render。

常用命令以当前官方版本为准，典型流程包括：

```bash
npx skills add heygen-com/hyperframes --full-depth
npx hyperframes doctor
npx hyperframes lint
npx hyperframes preview
npx hyperframes render -o output.mp4
```

## 31.6 Composition 文件结构

推荐：

```text
composition/
├── index.html
├── styles.css
├── animation.js
└── timeline.json
```

- `index.html`：视频轨、图片轨、Logo、产品 PNG、Super、Audio
- `styles.css`：版式、品牌色、字体、阴影、玻璃感、产品尺寸
- `animation.js`：GSAP timeline、位置、缩放、透明度、mask、reveal、气泡运动
- `timeline.json`：建议由 `storyboard.yaml` 派生

## 31.7 HyperFrames 如何做 Animatic

正式调用 Seedance 前，先将所有关键帧根据 storyboard 时长放入 Composition：

```text
S01_keyframe.png  4s
S02_keyframe.png  5s
S03_keyframe.png  5s
...
```

加入临时音乐、Super、简单推拉、Fade / Match Cut，输出：

```text
animatic_v001.mp4
```

此时重点判断：

- 开头是否抓人
- 每镜是否太长
- 产品是否出现太晚
- 音乐高潮是否对
- 中段是否掉节奏
- Packshot 是否留足时间

确认 Animatic 后再大量调用视频生成 API。

## 31.8 两类转场重新分工

### Generative Transition：交给 Seedance

适合柠檬→汁液、汁液→气泡、复杂 Morph、现实→超现实等真正需要生成式变化的镜头。

### Deterministic Transition：交给 HyperFrames

适合 Hard Cut、Fade、Mask、Wipe、Flash、Blur、Object Cover、Zoom、Typography transition、Product Reveal。

原则：

> 只有真的需要生成式变化的地方才让 Seedance 承担转场。

## 31.9 音频时间轴放进 Composition

推荐目录：

```text
assets/audio/
├── music/
├── sfx/
├── voice/
└── mix/
```

时间线示例：

```text
00.000   music_main.wav
03.850   lemon_crack.wav
19.300   juice_splash.wav
25.200   ice_crack.wav
30.500   bubble_rise.wav
47.000   bottle_open.wav
57.200   bubble_pop.wav
```

Claude 可以根据 storyboard 自动排第一版，再由人工做听感校正。

## 31.10 Packshot 优先使用 HyperFrames

推荐：

```text
官方产品 PNG / SVG
↓
HyperFrames
↓
背景
↓
阴影 / 反射
↓
冷凝水视觉层
↓
气泡
↓
Logo
↓
Super
↓
GSAP 动画
↓
Render
```

如果有真实产品视频，则优先使用真实视频，再用 HyperFrames 叠加 Logo / Super / Motion Graphics。

## 31.11 HyperFrames 与 FFmpeg 的关系

两者不是二选一：

```text
HyperFrames
=
Composition / Timeline / Browser Rendering

FFmpeg
=
编码 / 媒体底层工具
```

Python 侧仍保留 FFmpeg，用于媒体探测、转码、统一帧率/分辨率、音频预处理等；但不再建议用 Python 手搓整个复杂广告时间轴。

## 31.12 Claude / ZCode / Codex 新分工

### Claude CLI
Creative Director + Composition Orchestrator：
Brief、Concept、Storyboard、Shot Prompt、Seedance 调度、HyperFrames Composition、Timeline、动画和 Render。

### Codex
Pipeline Engineer：
Seedance Provider、Python CLI、Job System、Tests、HyperFrames 集成、FFmpeg、构建脚本和 Debug。

### ZCode
Production Workspace：
浏览项目、修改 YAML / HTML / CSS / JS、查看 Agent diff、日常操作，以及未来 MCP / Plugin 工作台。

## 31.13 第一阶段不要把 HyperFrames 做得过重

V0.1 只需要：

```text
关键帧
↓
HyperFrames Animatic
↓
Seedance 正式生成
↓
把 selected 视频替换进 Composition
↓
加 Logo / Super / BGM / SFX
↓
Render
```

不要第一天就做 Three.js 大型场景、自研 NLE、多轨可视化编辑器、云渲染、自动镜头重排。那些东西特别适合在截止日前毁掉本来能交付的项目。

## 31.14 加入 HyperFrames 后的最小闭环

```text
brand.md
↓
creative.md
↓
storyboard.yaml
↓
keyframes/
↓
HyperFrames Animatic
↓
Seedance generate
↓
generations/
↓
人工 select
↓
selected/
↓
HyperFrames Composition
↓
BGM / SFX / Logo / Super
↓
render
↓
final.mp4
```

## 31A. 更新后的技术栈

```text
Product Film Studio

Agent / Orchestration
├─ Claude CLI
├─ ZCode
└─ Codex

Planning
├─ Markdown
├─ YAML
└─ JSON

Image Generation
├─ Text-to-Image
├─ Image-to-Image
└─ Inpainting

Video Generation
├─ Seedance 2.0
├─ Image-to-Video
├─ Text-to-Video
├─ First/Last Frame
└─ Multi-reference

Generation Backend
├─ Python
├─ Pydantic
├─ Typer
├─ httpx
├─ SQLite
└─ Provider Adapter

Composition / Motion
├─ HyperFrames
├─ HTML
├─ CSS
└─ GSAP

Media
├─ Official PNG / SVG
├─ Generated Images
├─ Generated MP4
├─ Music
├─ SFX
└─ VO

Render / Media Processing
├─ HyperFrames
└─ FFmpeg

Final Human Polish
├─ CapCut
└─ DaVinci Resolve
```

## 31B. Product Film Studio 最终定位更新

加入 HyperFrames 后，Product Film Studio 不再只是“Agent 调视频 API”，而是：

> **Agentic Product Video Production System**

覆盖：

```text
Brief
→ Concept
→ Storyboard
→ Keyframe
→ Animatic
→ AI Generation
→ Variant Management
→ Selection
→ Composition
→ Motion Graphics
→ Audio
→ Brand Assets
→ Render
→ Final
```

其中：

```text
Seedance
=
Generative Layer

HyperFrames
=
Composition / Rendering Layer

Claude / ZCode / Codex
=
Agent / Engineering Layer
```

三层职责分离后，整个架构更适合真正的商业广告，也更适合沉淀为长期复用的工作流。

---

# 32. 制作流程

## Phase 01｜Brief Lock
冻结：

- 卖点
- 色彩
- 禁区
- 时长
- 文案

产物：

```text
brand.md
```

---

## Phase 02｜Concept Lock

确认：

```text
LEMON REPUBLIC：生爽发生
```

产物：

```text
creative.md
```

---

## Phase 03｜Storyboard

写完整 10–12 镜。

产物：

```text
storyboard.yaml
```

此时不要生成视频。

---

## Phase 04｜Moodboard

生成或寻找：

- 柠檬摄影
- 液体
- 冰
- 气泡
- 灯光
- 玻璃
- 黄色

最终挑：

```text
5–10 张
```

不要 100 张。

---

## Phase 05｜Keyframes

为重要镜头先做静态图。

优先：

```text
S01
S02
S05
S07
S08
S09
```

先让整支片静态看起来像同一个世界。

再开始视频。

这是非常重要的一步。

---

## Phase 06｜Animatic

把静态关键帧按照时长直接拼成视频。

哪怕图片完全不动。

例如：

```text
S01 4s
S02 5s
S03 5s
...
```

再配一条临时音乐。

这样你第一次能看到：

> 整条广告的节奏是否成立。

专业制作也会做类似 Previz / Animatic。

不要等 50 个昂贵视频都生成后才发现整个节奏不对。

---

# 32. Animatic 是新手最值得学习的一步

它相当于：

> 在拍电影前，先做一个廉价版本。

你会发现：

- 某镜头太长
- 开头不够快
- 中间无聊
- 产品出现太晚
- 文案太多
- 音乐高潮位置不对

全部可以在还没烧 API 钱之前修改。

---

# 33. 正式生成

不要：

```text
S01 → 满意
S02 → 满意
S03 → 满意
```

这种完全串行方式。

建议先：

```text
所有镜头生成 Draft
```

再：

```text
全片 Rough Cut
```

然后只把最重要的：

```text
Hero Shot
```

升级。

预算优先级：

```text
S01 Hook
★★★★★

S05 Cold Press
★★★★★

S07 Bubble
★★★★☆

S09 Reveal
★★★★★

S11 Packshot
★★★★★
```

---

# 34. 一个镜头生成几个版本

普通镜头：

```text
2–3
```

Hero Shot：

```text
4–6
```

不要一个 Prompt 生成 20 条。

生成更多并不会自动得到更好结果，只会得到一个需要花半小时观看的文件夹。

---

# 35. Prompt 应该怎么写

商业视频 Prompt 推荐结构：

```text
SUBJECT
+
ACTION
+
ENVIRONMENT
+
CAMERA
+
LIGHTING
+
MATERIAL
+
STYLE
+
CONSTRAINTS
```

例如：

```text
A single fresh whole lemon,
slowly compressed in a transparent premium glass mechanism,
fresh NFC lemon juice bursts naturally from the fruit,
microscopic citrus peel oil sprays into the air,
extreme macro commercial beverage photography,
slow controlled camera push-in,
bright high-key studio lighting,
clean lemon-yellow and transparent palette,
realistic fluid dynamics,
premium contemporary product advertising,
no text, no logo, no people.
```

比：

> “帮我生成一个超级酷的柠檬广告”

可靠得多。

---

# 36. Negative / Constraint 思维

即使某些 API 没有独立 negative_prompt 字段，也可以在 Prompt 中明确：

```text
no text
no letters
no logo
no distorted fruit
no extra objects
no surreal anatomy
no dark cinematic lighting
no cartoon style
```

不要写几十个。

只写真正容易失败的东西。

---

# 37. Generation Review｜看片检查什么

每个镜头生成后检查：

## 画面

- 主体是否正确
- 构图是否符合关键帧
- 是否有 AI artifact
- 液体是否合理
- 气泡有没有突然变形
- 光是否一致

## 运动

- 镜头有没有乱晃
- 运动方向是否正确
- 是否出现不必要 zoom
- 速度是否适合剪辑

## 品牌

- 是否符合黄色 / 透明 / 生爽
- 是否有脏乱背景
- 是否出现乱码文字

## 剪辑

- 开头和末尾有没有可用区域
- 能不能和前后镜头接上

---

# 38. QA 不应该完全自动化

以后可以用视频理解模型自动给分。

但最终必须：

```text
AI 初筛
+
人类选择
```

AI Reviewer 可以判断：

- 是否有乱码
- 是否偏离 Prompt
- 是否有明显形变
- 是否保持颜色
- 运动是否剧烈

但：

> “这个镜头到底爽不爽”

最终还是创意判断。

---

# 39. 自动 Rough Cut

当 selected/ 已经有：

```text
S01.mp4
S02.mp4
...
S11.mp4
```

执行：

```bash
studio assemble
```

生成：

```text
roughcuts/v001.mp4
```

第一版只需要：

- 按时间顺序拼接
- 基础音频
- 简单 fade
- 分辨率统一

不要第一版实现复杂特效。

---

# 40. 最终人工剪辑

最后进入 CapCut / DaVinci。

你主要做：

- 精确剪切
- 节奏
- 音乐
- 音效同步
- Super
- Logo
- 产品官方素材
- 简单调色
- 最终转场
- 导出

因此即使我们叫：

> Agentic Video Workflow

也不是要消灭人工。

最专业的方式反而是：

> AI 负责大量生成和重复劳动，人负责审美与最终决策。

---

# 41. 音频工作流

文件夹：

```text
audio/
├── music/
├── sfx/
├── voice/
└── mix/
```

时间轴：

```text
Video
│
├── Music
│
├── SFX
│   ├── impact
│   ├── liquid
│   ├── bubble
│   └── bottle
│
└── Voice
```

不要把所有声音烧成一条之后再改。

保持分轨。

---

# 42. 产品 Hero Shot 最安全的制作方式

优先级：

## A
真实产品视频。

最好。

## B
产品 3D。

很好。

## C
官方透明 PNG + AI 背景 + 后期运动。

非常可用。

## D
AI 直接生成完整包装。

最后选择。

因此 Packshot：

```text
AI background
↓
product PNG
↓
shadow
↓
reflection
↓
condensation
↓
particles
↓
logo
```

这比要求 Seedance 精确记住包装稳定得多。

---

# 43. Version Control

所有东西要版本化：

```text
S05_prompt_v01.md
S05_prompt_v02.md

S05_v001.mp4
S05_v002.mp4

roughcut_v001.mp4
roughcut_v002.mp4
```

禁止：

```text
final.mp4
final2.mp4
final真的最终.mp4
final这次一定最终.mp4
```

这种命名是地球视频行业跨文化统一传统，我们尽量不要继承。

---

# 44. Manifest

每次生成保存：

```json
{
  "shot_id": "S05",
  "version": 3,
  "provider": "seedance",
  "model": "dreamina-seedance-2-0-260128",
  "mode": "image_to_video",
  "prompt_file": "prompts/S05_v03.md",
  "reference": "keyframes/S05.png",
  "job_id": "...",
  "status": "SUCCEEDED",
  "output": "generations/S05/v003.mp4"
}
```

未来你才能知道：

> 这个好镜头当初到底是怎么生成的。

---

# 45. Failure Handling

需要处理：

## 401 / 403
API Key / 权限 / 模型开通。

## 429
限流。

策略：

```text
指数退避
+
最大重试
```

## Timeout
不要认为失败。

重新查询 job。

## Generation Failed
保存错误。

不要覆盖任务。

## Download Failed
生成任务可能已经成功。

只重新下载。

---

# 46. 成本控制

每个镜头提前设：

```yaml
budget:
  draft_variants: 2
  final_variants: 4
```

流程：

```text
低成本 Draft
↓
全片检查
↓
选重要镜头
↓
高质量 Final
```

不要从第一镜就全最高质量。

---

# 47. 第一阶段的 Definition of Done

整个系统第一版不需要很高级。

只要做到：

```text
Claude：

“生成 S01 三个版本。”

↓

CLI 读取 storyboard.yaml

↓

调用 Seedance

↓

保存 job_id

↓

自动轮询

↓

下载：

S01_v001.mp4
S01_v002.mp4
S01_v003.mp4

↓

manifest 记录完整
```

这个跑通以后：

> 整套系统就成立了。

---

# 48. 开发路线

## V0.1｜Seedance Client

完成：

```text
submit
status
download
```

---

## V0.2｜Shot Runner

```text
storyboard.yaml
↓
generate S01
```

---

## V0.3｜Variants

```text
--variants 3
```

---

## V0.4｜Job DB

SQLite。

---

## V0.5｜Rough Cut

FFmpeg。

到这里已经可以完成比赛。

---

## V0.6｜Automatic Review

接视频理解模型。

---

## V0.7｜Provider Router

```text
Seedance
Runway
Veo
```

---

## V1.0｜MCP

暴露：

```text
get_project
get_storyboard
generate_shot
get_generation_status
review_shot
select_shot
assemble_video
```

---

# 49. 最终 Product Film Studio

长期结构：

```text
                     USER
                       │
                       ▼
               Claude / ZCode
                       │
                       ▼
              PRODUCT FILM STUDIO
                       │
        ┌──────────────┼──────────────┐
        │              │              │
     Creative       Generation       Review
        │              │              │
        ▼              ▼              ▼
   Storyboard       Provider       Video QA
                       │
             ┌─────────┼─────────┐
             ▼         ▼         ▼
         Seedance     Veo     Runway
             │
             └─────────┬─────────┘
                       ▼
                  Selected
                       │
                       ▼
                    FFmpeg
                       │
                       ▼
                  Rough Cut
                       │
                       ▼
                Human Finishing
                       │
                       ▼
                    FINAL
```

---

# 50. 这次你真正需要学习的东西

不要试图先成为“视频专业人士”。

你只需要在这个项目里依次理解：

1. Brief
2. Concept
3. Storyboard
4. Shot
5. Keyframe
6. Camera
7. Lighting
8. Transition
9. Editing rhythm
10. Music
11. SFX
12. Packshot
13. Color consistency
14. Export

每完成一个镜头，你都会自然理解它们。

这比先看二十小时“影视制作入门课程”再动手有效得多。

---

# 51. 最终工作原则

## 原则 1
先静态，再动态。

```text
Storyboard
↓
Keyframes
↓
Animatic
↓
Video
```

---

## 原则 2
先全片，再 Hero Shot。

不要一个镜头磨三小时，剩余九个还不存在。

---

## 原则 3
产品真实度优先于 AI 炫技。

---

## 原则 4
所有文字后期。

---

## 原则 5
所有生成都版本化。

---

## 原则 6
Agent 负责执行，人负责最终审美判断。

---

## 原则 7
工作流不绑定 Seedance。

Seedance 是 Provider，不是整个产品。

---

# 52. 最终项目成果应该有两份

## 成果 A｜比赛作品

**LEMON REPUBLIC：生爽发生**

约 55 秒 AIGC Product Hero Film。

---

## 成果 B｜工程作品

# Product Film Studio

描述：

> A provider-agnostic agentic workflow for planning, generating, reviewing and assembling short-form product films.

功能：

```text
Brief
→ Concept
→ Storyboard
→ Keyframes
→ Video Generation
→ Variants
→ Review
→ Selection
→ Rough Cut
→ Export
```

这样这次比赛不是一次性消耗。

它会沉淀成真正可以进入 GitHub 和作品集的项目。

---

# 53. 推荐你现在立刻执行的顺序

Day / Step 1：

```text
整理官方产品素材
↓
冻结 brand.md
```

Step 2：

```text
确认这份 11 镜 Storyboard
```

Step 3：

```text
制作 S01 / S05 / S07 / S09 四张关键帧
```

Step 4：

```text
把全部分镜做成静态 Animatic
```

Step 5：

```text
Codex 实现 Seedance client
submit/status/download
```

Step 6：

```text
Claude CLI 跑：
generate S01 --variants 3
```

Step 7：

```text
把第一条镜头完整跑通
```

Step 8：

```text
批量生产 Draft
```

Step 9：

```text
FFmpeg Rough Cut
```

Step 10：

```text
只升级 Hero Shots
```

Step 11：

```text
人工做音乐 / 音效 / 字幕 / 包装 / 调色
```

Step 12：

```text
最终导出
```

---

# 54. 资料与技术依据

本方案技术部分参考截至 2026-08-21 的官方资料：

## BytePlus ModelArk
- Dreamina Seedance 2.0 series tutorial  
  https://docs.byteplus.com/api/docs/ModelArk/2291680
- Video Generation API / Create video generation task  
  https://docs.byteplus.com/api/docs/ModelArk/1520757

官方文档截至 2026-08-07 更新，当前 Seedance 2.0 系列支持文本、图片、视频、音频等多模态输入，并提供文生视频、首帧、首尾帧、多模态参考、视频编辑和扩展等能力。

## Claude Code
- MCP documentation  
  https://code.claude.com/docs/en/mcp

Claude Code 当前支持 HTTP、stdio 等 MCP 接入方式；本项目第一阶段仍建议直接让 Claude 调本地 CLI，待生成管线稳定后再封装 MCP。

## ZCode
- MCP documentation  
  https://zcode.z.ai/en/docs/mcp-services

ZCode 当前支持 stdio、HTTP、SSE MCP，并可导入 Claude Code、Codex CLI 等已有 MCP 配置。

## OpenAI Codex
- Codex use cases / workflows  
  https://developers.openai.com/codex/use-cases

Codex 官方工作流中明确包含“创建一个 Codex 可以调用的 CLI”，这正适合本项目将视频 Provider 封装成统一命令行接口。

---

# 55. 一句话总结

这次不要把目标定成：

> “学会用 Seedance 做一条视频。”

而要定成：

> **用「柠檬共和国」作为第一个真实案例，学会完整制作一条商业 Product Film，同时构建一个 Claude / ZCode / Codex 都能使用的 Product Film Studio 工作流。**

第一版只需要真正跑通：

```text
Storyboard
→ Keyframe
→ Seedance
→ Variants
→ Select
→ FFmpeg Rough Cut
```

后面所有自动 QA、Model Router、MCP、多 Agent 都是在这条主干上逐渐生长，而不是反过来。


---

## V1.1 工作流更新说明

加入 HyperFrames 后，推荐主线从：

```text
Storyboard
→ Keyframe
→ Seedance
→ Variants
→ Select
→ FFmpeg Rough Cut
```

更新为：

```text
Storyboard
→ Keyframe
→ HyperFrames Animatic
→ Seedance
→ Variants
→ Select
→ HyperFrames Composition
→ Logo / Super / BGM / SFX
→ Render
→ Human Final Polish
```

核心思想不变：生成模型负责创造难以实拍的动态镜头，HyperFrames 负责把镜头、官方品牌资产和声音组织成一条可精确控制、可重复渲染、可继续由 Agent 修改的专业广告。
