# Lemon-Debi 交接文档：Claude CLI

> 交接日期：2026-08-23
>
> 接手工具：Claude CLI
>
> 当前分支：`main`
>
> 当前目标：按 `docs/production/柠檬共和国广告执行方案.md` 继续完成 G0 后的生产准备，不越过后续 Gate。

## 1. 开始前先做什么

在 `D:\code\Lemon-Debi` 中启动 Claude CLI，然后先阅读本文件，不要立即修改：

```powershell
Set-Location -LiteralPath 'D:\code\Lemon-Debi'
git status --short --branch
git log --oneline -7
git lfs fsck
claude
```

Claude CLI 的第一条提示词：

```text
先阅读 production/handoff-claude-cli.md，并按其中的事实源、修改边界、Gate 和提交规则工作。
先只读检查当前 Git 状态与下一步输入文件，报告你准备执行的单一步骤；不要一次跨越多个步骤。
```

## 2. 项目目标与范围

- 项目：LEMON REPUBLIC / 《生爽发生》
- 交付用途：仅用于本次比赛评审。
- 目标版本：16:9、1920×1080、58 秒以内；当前 11 镜时间轴为 58 秒。
- 形式：无人物 Product Hero Film，产品是主角。
- 当前 Gate：G0 已通过，仅限比赛评审。
- 禁止事项：公开发布、商业投放、push、付费生成、Seedance API 调用、对外发送文件，均未授权。
- 用途一旦变为公开发布或商业投放，必须重新打开 G0，不能沿用本次比赛审批结论。

## 3. 事实源优先级

按以下顺序解决冲突，不要用网络文章覆盖仓库内比赛资料：

1. `production/approvals.md`：用户已经锁定的范围、SKU、包装和用语。
2. `docs/brief/赛道三：柠檬共和国-轻卡柠檬饮料系列.md`：比赛命题与允许的产品方向。
3. `assets/`：Logo、包装、产品比例、颜色和文字的真实素材来源。
4. `docs/reference/brand/柠檬共和国_Business Plan_250409(1).pdf`：2025-04-09 品牌资料快照。
5. `docs/creative/current/Product_Film_Studio_柠檬共和国_完整方案_V1.1_HyperFrames.md`：当前创意与技术方案。
6. `docs/production/柠檬共和国广告执行方案.md`：逐步执行顺序、Gate 和验收标准。
7. 网络资料：只作补充核验；记录 URL、核验日期、适用 SKU 和不确定性。

若来源冲突，保留冲突并标记 `UNKNOWN`，不要自行选择对项目影响较大的新事实。

## 4. 已锁定决策

### 4.1 产品与输出

| 决策项 | 锁定结果 |
|---|---|
| 主推 SKU | 云雾柠檬气泡果汁 470mL |
| 比赛指定包装 | `assets/product/cloudy-series/lemon/云雾柠檬470mL.png` |
| 备选 1.25L | 不进入主片，仅作品牌资料参考 |
| 主画幅 | 16:9 |
| 主分辨率 | 1920×1080 |
| 目标时长 | 58 秒；允许最终成片 52-58 秒 |
| 人物策略 | 主片不使用人物；历史人物视觉只作气质参考 |

包装约束：S09-S11 只使用指定 PNG 合成。允许等比缩放、合成阴影和冷凝水；不得修改瓶型、标签、比例或包装文字，不得让生成模型重绘产品。

### 4.2 广告语言

批准用于比赛评审：

- 片名与创意主题：`生爽发生`
- 品类语：`新一代果汁气泡`
- 高潮语：`生爽冒泡`
- S02：`生。`
- S03：`鲜食级好果`
- S04：`12H 鲜榨`
- S05：`整果冷榨`
- S09：`云雾柠檬`
- S11：`新一代果汁气泡 → 生爽发生 → 官方 Logo`
- `初榨 NFC 生柠檬原汁` 只用于项目说明，不作为大字 Super。

不得进入本片文字层：

- `无添加`
- `低温锁鲜`
- `整果冷压`，统一改为 `整果冷榨`
- `第一`、`首创`、`最佳`、`领先` 等未经专项证据支持的表述

S01、S06、S08、S10 不放 Super，用画面和声音表达。

## 5. 已完成工作

| 步骤 | 状态 | 证据 |
|---|---|---|
| 第 0 步：决策清单 | 完成 | `production/approvals.md` |
| 第 1 步：比赛评审用语 | 完成 | G0 结论与执行方案已同步 |
| 第 2 步：版本管理 | 完成 | `.gitignore`、`.gitattributes`、Git LFS |
| 第 3 步：最小生产目录 | 完成 | README 和各目录 `.gitkeep` |

相关提交：

```text
1087af4 chore: establish minimal production structure
ed432f0 chore: configure git lfs and production ignores
32c8bf9 docs: lock competition review scope and claims
af6c8bf docs: lock advertising language system
1f639fa docs: establish production approval checklist
```

截至本交接文档提交后：

- `main` 比 `origin/main` 预计领先 6 个提交。
- 工作区干净。
- Git LFS 已跟踪 28 个 PNG/JPG/PDF，`git lfs fsck` 通过。
- 上述提交和 LFS 对象尚未 push。
- 没有执行历史重写；旧提交仍包含普通 Git 二进制 blob。

## 6. 当前真实能力边界

已经存在：

- Brief、Business Plan、V1.1 创意方案和逐步执行方案。
- 官方 Logo、产品 PNG 和历史视觉参考。
- G0 决策记录、Git LFS 和生产目录骨架。

尚不存在：

- `production/brand.md`
- `production/creative.md`
- `storyboard/storyboard.yaml`
- `pyproject.toml`
- `tests/test_storyboard.py`
- Hero Keyframe、Moodboard、Animatic、HyperFrames composition
- Seedance 客户端、CLI、SQLite job 数据和 manifest
- 任何已生成、已渲染或已验收的视频

不要把方案中的命令或目录描述成已经实现或运行通过。

## 7. 接下来按顺序执行

每次只完成一个步骤，验证后单独提交，再进入下一步。

### 第 4 步：创建 `production/brand.md`

允许修改：

- `production/brand.md`

禁止修改：

- `production/approvals.md`
- `docs/brief/`
- `docs/creative/`
- `assets/`
- storyboard、代码和依赖文件

内容要求：

- 只记录有来源的品牌事实、比赛批准用语、禁用表述、颜色方向、包装规则、Logo 规则和视觉禁区。
- 每条事实标记 `BRIEF`、`USER_APPROVAL`、`ASSET`、`BUSINESS_PLAN` 或 `UNKNOWN`。
- `UNKNOWN` 不得写成已确认事实。
- 产品路径固定指向 `assets/product/cloudy-series/lemon/云雾柠檬470mL.png`。
- Logo 只引用 `assets/brand/logo/`；主 Logo 文件、精确安全区、字体和精确品牌色仍为 `UNKNOWN`。
- 明确本片只用于比赛评审。

验收：

- 与 `production/approvals.md` 无冲突。
- 不出现已拒绝的三条文字。
- 不虚构 HEX、字体、Logo 安全区或当前全国零售包装结论。
- `git diff --check` 通过。

建议提交：

```text
docs: establish competition brand constraints
```

### 第 5 步：创建 `production/creative.md`

先完成并提交第 4 步，再执行本步。

允许修改：

- `production/creative.md`

输入：

- `docs/brief/`
- `production/brand.md`
- 当前 V1.1 方案

内容要求：

- 一页内完成，3 分钟可读完。
- 只保留一个传播目标：让观众记住“柠檬共和国 = 新一代、生爽、真实的果汁气泡”。
- 包含受众、单一传播目标、情绪曲线、视觉母题、声音策略、禁区和结尾记忆点。
- 不修改 11 镜结构，不增加未经批准的产品声明。
- 无法解决的冲突放入 `Open Questions`。

建议提交：

```text
docs: distill product film creative direction
```

### 第 6 步：创建 storyboard 与测试

先完成并提交第 5 步，再执行本步。

允许创建或修改：

- `storyboard/storyboard.yaml`
- `tests/test_storyboard.py`
- `pyproject.toml`
- 依赖锁文件

技术要求：

- Python 3.12，使用 `uv`。
- 只加入 PyYAML 和 pytest；不要提前加入 Seedance、Typer、httpx 或数据库依赖。
- S01-S11 连续，总时长严格等于 58 秒。
- 每镜包含 `id`、`duration`、`purpose`、`generation.mode`、`visual`、`camera`、`lighting`、`references`、`super`、`transition`、`audio`、`acceptance` 和 `status`。
- 所有引用路径必须存在。
- S09-S11 只通过真实 PNG 合成产品；S01-S08 不出现包装。
- Super 必须与本文件第 4.2 节一致。
- 顶部 approval 初始为未批准状态，用户检查后才能改成 `approved`。

验证命令：

```powershell
uv sync
uv run pytest tests/test_storyboard.py
```

若 `uv sync` 需要网络、下载依赖或遇到权限问题，先报告，不要改用全局 pip 或系统安装规避。

建议提交：

```text
feat: define validated 58-second storyboard
```

## 8. Git 与文件规则

- 开始每一步前运行 `git status --short --branch`。
- 保留已有提交和用户修改；不要 amend、reset、checkout 覆盖或重写历史。
- 每个步骤只暂存明确列出的文件，提交前运行 `git diff --cached --check` 并检查暂存文件名。
- 不 push。当前 LFS 对象尚未上传，未来 push 会涉及网络和 LFS 上传，必须由用户另行确认。
- `.env`、生成视频、粗剪和最终大文件不得纳入 Git。
- PNG、JPG、PDF 已由 `.gitattributes` 交给 Git LFS；不要移除或绕过 LFS。
- Windows 使用 `npm.cmd` / `npx.cmd`；Python 项目使用 `uv`。

## 9. 当前不应执行

- 不生成 Moodboard 或关键帧，直到第 4-7 步完成并复核 storyboard。
- 不运行 HyperFrames init，直到 11 张批准静态帧准备完成。
- 不调用图像或视频付费模型。
- 不实现 Seedance V0.1、MCP、Web UI 或多 Provider。
- 不复制、重命名或编辑官方产品 PNG 和 Logo。
- 不决定字体、精确品牌色、Logo 主版本、音乐或交付编码参数；这些仍为 `UNKNOWN`，按执行方案对应节点确认。

## 10. 第 4 步可直接使用的提示词

```text
目标：只完成 production/brand.md。
允许修改：production/brand.md。
禁止修改：production/approvals.md、docs/、assets/、storyboard/、tests/ 和依赖文件。
输入来源：production/handoff-claude-cli.md、production/approvals.md、比赛 Brief、Business Plan、V1.1、官方产品图和 Logo。

只写有来源的品牌事实、比赛批准用语、禁用表述、颜色方向、产品包装规则、Logo 规则和视觉禁区。
每条事实标记 BRIEF、USER_APPROVAL、ASSET、BUSINESS_PLAN 或 UNKNOWN。
UNKNOWN 不得写成已确认事实。
主推 SKU 固定为云雾柠檬气泡果汁 470mL；指定包装固定引用 assets/product/cloudy-series/lemon/云雾柠檬470mL.png。
“无添加”“低温锁鲜”“整果冷压”不得进入本片文字层。
不要创建 storyboard、代码、依赖或其他文件。

完成后运行 git diff --check，报告修改文件、来源边界、验证结果和未覆盖风险。先不要提交，等我检查。
```
