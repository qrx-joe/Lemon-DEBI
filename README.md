# Lemon-Debi

柠檬共和国 AI 商业广告项目。当前已锁定比赛评审范围、主推 SKU、指定包装和广告语言，并建立第一阶段生产目录；尚未创建 storyboard、Animatic 或视频生成代码。

## 快速入口

- [比赛 Brief](docs/brief/赛道三：柠檬共和国-轻卡柠檬饮料系列.md)
- [当前制作方案 V1.1](docs/creative/current/Product_Film_Studio_柠檬共和国_完整方案_V1.1_HyperFrames.md)
- [逐步执行方案](docs/production/柠檬共和国广告执行方案.md)
- [品牌 Business Plan](docs/reference/brand/柠檬共和国_Business%20Plan_250409%281%29.pdf)
- [项目扫描与整理报告](docs/项目扫描与整理报告.md)

## 目录职责

```text
docs/                 Brief、品牌参考、当前方案与历史方案
production/           审批、品牌约束、创意与制作复核记录
storyboard/shots/      结构化分镜及镜头补充资料
prompts/               按镜头和版本保存的生成 Prompt
keyframes/             Moodboard、候选关键帧与批准静态帧
generations/           原始生成媒体；内容默认不纳入 Git
selected/              入选镜头及其选择关系
assets/                Logo、产品图、历史视觉与授权音频
roughcuts/             Animatic 和粗剪输出；内容默认不纳入 Git
final/                 最终输出与交付包；内容默认不纳入 Git
tests/                 storyboard 与后续生产工具测试
backups/               原始压缩包备份
archive/               不参与制作、但暂时保留的系统元数据
```

## 事实源优先级

1. `docs/brief/`：本次比赛的交付命题与风格约束。
2. `assets/`：Logo、包装、产品比例与视觉细节的真实来源。
3. `docs/reference/brand/`：品牌背景资料；其中商业数据是 2025-04-09 快照。
4. `docs/creative/current/`：当前执行方案。
5. `docs/creative/archive/`：只读历史版本，不与当前方案并行编辑。

## 当前状态

G0 已在“仅用于比赛评审”的范围内通过：主推云雾柠檬 470mL，使用仓库黄盖官方 PNG，主片为 16:9、1920×1080、58 秒、无人物 Product Hero Film。详细边界见 [`production/approvals.md`](production/approvals.md)。

下一阶段创建 `production/brand.md`、`production/creative.md` 和 `storyboard/storyboard.yaml`。当前目录只是生产骨架，不代表 Animatic、视频生成或渲染能力已经实现。

PNG、JPG 和 PDF 使用 Git LFS。`generations/`、`roughcuts/` 和 `final/` 只保留目录占位，生成媒体与交付大文件不纳入 Git。
