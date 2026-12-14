# 设计师级海报 Skill

[English](README.md) · **中文**

- **在线使用**：[https://www.summagraph.com/poster](https://www.summagraph.com/poster)

一个海报生成 **Agent Skill**，基于**「纯文本驱动 + 基因与变量分离」**视觉语法架构，把任意形式的文本转化为生产级、设计师水准的海报。

![32 种海报风格，使用 GPT-Image 生成，按 4 行 8 列网格排列](examples/poster-grid-zh.jpg)

输入文本可以是整理好的结构化信息，也可以是随手写的一段活动通知或产品文案——Skill 会自动提炼信息层级、匹配 **32 张去题材化视觉语法卡**之一、为当前主题现场重新设计视觉变量（设计装置、主题色盘、构图骨架、装饰克制）、组装高精度生图 Prompt，并调用宿主 Agent 已具备的生图工具完成渲染与视觉自检。

---

## 当前版本更新内容（v2.1 双通道参考图与英文排版升级）

- **智能双通道参考图支持（按需启用，对纯文本路径零影响）**：默认仍走纯文本零内置参考图范式；当用户附带自定义图片时，Skill 会结合文案意图自动分类并通过 `references/reference-assets.md` 分流处理：
  - **通道 A（图生图 Img2Img）**：商品实物图、人物肖像、实景照、风格/构图参考图直接交给支持参考图的生图后端，在保持主体一致性的同时融入所选视觉语法风格。
  - **通道 B（二维码与严格 Logo 像素级后贴合）**：二维码（含小程序码）与严格品牌 Logo **绝不送入生图模型**——生图时仅在提示词中预留风格融合的干净贴位，渲染出 `poster_raw.png` 后由内置脚本 `scripts/composite_overlay.py`（Python + Pillow）精确贴合，自带静默区保护、空卡自动吸附、可选去底与扫码校验。
- **英文海报「中文画面引擎 + 西文字体映射」**：始终只维护一套 **32 张中文视觉语法卡**（`references/styles/*.md`），生成英文海报（`--lang en`）时继续用凝练中文描述材质、光影与构图张力，同时通过 6 类西文字体映射规则将东方书法/竖排基因精准转译为地道拉丁展示体（Trajan、Garamond、Didone、Druk、Helvetica Black、Poster Gothic 等），彻底消除伪毛笔英文与别扭竖排字母。
- **纯文本驱动范式 + 基因与变量分离（v2.0）**：32 张去题材化视觉语法卡（**锁定基因 + 开放变量 + 触发锚词**），已在 **MiniMax H3**、**GPT-Image**、**Seedream 5.0 Flash** 与 **Seedream 5.5** 完成全部 256/256 中英文端到端实测——[点击查看四模型对比画廊](https://howardz27.github.io/poster-generator-skill/)。
- **原生排版与工艺防跑偏升级**：强化逐字文案映射、`prompts/poster.md` 纯净生图提示词隔离、精确画幅像素映射、禁止凭空添加二维码/水印/按钮，以及前景压字景深与纸张肌理控制。

---

## 方案思路与流程图

![Poster Generator Skill 架构与流程图](examples/architecture-zh.png)

> 可编辑源文件：[examples/architecture-zh.drawio](examples/architecture-zh.drawio)（可直接导入 [next-ai-draw-io](https://github.com/DayuanJiang/next-ai-draw-io) 或 draw.io 二次编辑）

---

## 特性

- **32 种去题材化视觉语法风格** —— 覆盖商业冲击、现代主义与编辑、科技与未来界面、东方留白与水彩、路径指南与手账、概念隐喻与手作 6 大风格家族。
- **默认纯文本驱动 + 双通道参考图扩展** —— 零内置模板图；当用户提供商品图、人物图、风格参考图时自动走图生图通道，提供二维码/严格 Logo 时自动走「预留贴位 + 内置 `scripts/composite_overlay.py` 像素级后贴合」通道。
- **生图模型无关** —— 不绑定单一模型，在 **GPT-Image**、**MiniMax H3**、**Seedream 5.0 Flash / 5.5** 等主流生图后端上均能稳定发挥高水准。
- **原生高密度中英文排版** —— 由生图模型原生渲染全部标题、副标、列表与日期（英文内置西文字体映射规则），无需后期代码贴字。
- **全比例原生自适应** —— 原生支持 `9:16`、`3:4`、`2:3`、`4:5`、`1:1`、`4:3`、`3:2`、`16:9`。
- **完整可复盘链路** —— 自动保留 `source-*.md -> prompts/poster.md -> poster.png`（启用二维码/Logo 贴合时同时保留底图 `poster_raw.png`），方便复盘与微调。

---

## 环境要求

- **宿主 Agent 必须能调用至少一种图像生成能力**（如 GPT-Image、MiniMax H3、Seedream 或任意生图 Skill / MCP 工具）。
- **可选（仅在使用通道 B 二维码 / 严格 Logo 贴合时需要）**：Python 3 + `Pillow`（`pip install pillow`），供内置 `scripts/composite_overlay.py` 使用（安装 `opencv-python` 可自动开启二维码扫码校验）。

---

## 安装与使用

### 方式一：一行命令安装（推荐）

自动适配 **Antigravity**、**Claude Code**、**Codex**、**Cursor**、**OpenCode** 等主流 Agent 客户端：

```bash
npx skills add howardz27/poster-generator-skill
```

### 方式二：按客户端手动 `git clone`

| 客户端 | 全局安装路径 | 项目级路径 |
|---|---|---|
| **Antigravity** | `~/.gemini/config/skills/poster-generator`（或 `~/.agents/skills/poster-generator`） | `.agents/skills/poster-generator` |
| **Claude Code** | `~/.claude/skills/poster-generator` | `.claude/skills/poster-generator` |
| **Codex** | `~/.agents/skills/poster-generator` | `.agents/skills/poster-generator` |
| **Pi / 其他 Agent** | `~/.agents/skills/poster-generator`（或传 `--skill <路径>`） | `.agents/skills/poster-generator` |

<details>
<summary>展开手动安装命令</summary>

**Antigravity**（内置生图能力，安装即用）：
```bash
git clone https://github.com/howardz27/poster-generator-skill.git \
  ~/.gemini/config/skills/poster-generator
```

**Claude Code**（需已接入生图 Skill 或 MCP 工具，安装后重启发现）：
```bash
git clone https://github.com/howardz27/poster-generator-skill.git \
  ~/.claude/skills/poster-generator
```

**Codex / 通用 `.agents` 目录**：
```bash
git clone https://github.com/howardz27/poster-generator-skill.git \
  ~/.agents/skills/poster-generator
```

</details>

### 调用示例

直接用自然语言描述海报需求即可（在 Claude Code 中可用 `/poster-generator`，在 Codex 中可用 `$poster-generator` 显式触发）：

```text
帮我做一张这个活动的 9:16 竖版中文海报（风格可选，例如 swiss-editorial）
主题：2026 设计系统大会
时间：2026年6月26日–6月28日 · 上海
...
```

- 可在自然语言中直接指定**风格 ID**（见下文 32 种）、**画幅比例**（`9:16`、`3:4`、`2:3`、`4:5`、`1:1`、`4:3`、`3:2`、`16:9`）、**语言**、**生图后端**，或直接附上**参考图路径**（如商品实拍图、人物照、活动二维码、品牌 Logo，Skill 会自动识别用途并分流处理）。
- 不指定风格时，Skill 会根据文案密度、主体题材与情绪基调自动推荐最匹配的风格方案。

---

## 参考图支持（双通道分流）

默认仍走纯文本、零内置参考图路径（对纯文本生成零影响）。当你在自然语言中附上自己的图片（或通过 `--ref` 传入）时，Skill 会结合文案意图自动分类并按 [`references/reference-assets.md`](references/reference-assets.md) 分流处理：

- **通道 A — 图生图（`product` 商品图 / `portrait` 人物照 / `scene` 实景 / `style_layout` 风格构图参考）**：传给支持参考图的生图后端，在融入所选视觉语法风格的同时，保持商品完整轮廓（遵循出血边界规则，90%–100% 完整入画）或人物相貌一致性。
- **通道 B — 留位 + 像素级精确贴合（`qr_code` 二维码 / `strict_logo` 严格品牌 Logo）**：**绝不传给生图模型**。生图阶段仅在提示词中预留与画面融合的干净贴位，渲染底图 `poster_raw.png` 后由内置脚本 [`scripts/composite_overlay.py`](scripts/composite_overlay.py) 像素级贴合，确保静默区完整、Logo 不变形、二维码可直接扫通。

### 三组参考图端到端示例（`pi + DeepSeek v4.1 Flash + GPT-Image`）

以下示例中的二维码均为像素级后贴合的真实二维码，扫码可直接跳转至 `https://www.summagraph.com`。

| 场景与输入素材 | 中文成品（9:16） | English 成品（9:16） |
|---|:-:|:-:|
| **1. 商品实拍图（图生图）+ 真实二维码（精确贴合）**<br />风格：`editorial-hero-photo`<br /><br /><img src="examples/ref-cases/assets/coffee_tin.jpg" width="110" alt="商品实拍图" /> <img src="examples/ref-cases/assets/qr-summagraph.png" width="110" alt="summagraph.com 二维码" /><br /><sub>通道 A 完整保留商品罐身造型与字样，通道 B 在底部深色栏预留贴位并像素级贴合可扫二维码。</sub> | <img src="examples/ref-cases/case1-product-qr-zh.jpg" width="200" alt="商品图+二维码 中文" /> | <img src="examples/ref-cases/case1-product-qr-en.jpg" width="200" alt="商品图+二维码 英文" /> |
| **2. 纯文本底图 + 严格品牌 Logo + 真实二维码（双通道 B 贴合）**<br />风格：`swiss-editorial`<br /><br /><img src="examples/ref-cases/assets/logo_atelier_dark.png" width="140" alt="品牌 Logo" /><br /><img src="examples/ref-cases/assets/qr-summagraph.png" width="110" alt="summagraph.com 二维码" /><br /><sub>无需图生图，纯文本渲染高质量瑞士网格底图，通道 B 分别在左上角与右下角像素级贴合原版 Logo 与二维码。</sub> | <img src="examples/ref-cases/case2-logo-qr-pure-zh.jpg" width="200" alt="Logo+二维码 中文" /> | <img src="examples/ref-cases/case2-logo-qr-pure-en.jpg" width="200" alt="Logo+二维码 英文" /> |
| **3. 人物肖像照（图生图）+ 严格品牌 Logo（精确贴合）**<br />风格：`magazine-type-layer`<br /><br /><img src="examples/ref-cases/assets/speaker_portrait.jpg" width="110" alt="主讲人肖像" /><br /><img src="examples/ref-cases/assets/logo_atelier_dark.png" width="140" alt="品牌 Logo" /><br /><sub>通道 A 保留人物相貌并与杂志巨字自然穿插，通道 B 在底部高对比区域像素级贴合主办方原版 Logo。</sub> | <img src="examples/ref-cases/case3-portrait-logo-zh.jpg" width="200" alt="人物肖像+Logo 中文" /> | <img src="examples/ref-cases/case3-portrait-logo-en.jpg" width="200" alt="人物肖像+Logo 英文" /> |

---

## 风格列表（共 32 种）

以下全部示例均为 **GPT-Image 端到端生成的 9:16 中文成品**（`pi + DeepSeek v4.1 Flash + poster-generator skill`）。如需同屏对比 **MiniMax H3、GPT-Image、Seedream 5.0 Flash 与 Seedream 5.5** 的四模型成图效果并查看完整 Prompt，请访问 **[在线四模型对比画廊（中文版）](https://howardz27.github.io/poster-generator-skill/)** 或 **[English Gallery](https://howardz27.github.io/poster-generator-skill/en.html)**。

|  |  |  |  |
|:-:|:-:|:-:|:-:|
| <img src="examples/zh/kinetic-action-type.jpg" width="180" alt="kinetic-action-type" /> | <img src="examples/zh/inflatable-transparent-pop.jpg" width="180" alt="inflatable-transparent-pop" /> | <img src="examples/zh/watercolor-field-notes.jpg" width="180" alt="watercolor-field-notes" /> | <img src="examples/zh/japanese-ma-minimal.jpg" width="180" alt="japanese-ma-minimal" /> |
| 动感巨字景深摄影风<br />`kinetic-action-type` | 透明充气波普展风<br />`inflatable-transparent-pop` | 水彩博物手记风<br />`watercolor-field-notes` | 日式留白禅意风<br />`japanese-ma-minimal` |
| <img src="examples/zh/luxury-editorial.jpg" width="180" alt="luxury-editorial" /> | <img src="examples/zh/swiss-editorial.jpg" width="180" alt="swiss-editorial" /> | <img src="examples/zh/glassmorphism-ui.jpg" width="180" alt="glassmorphism-ui" /> | <img src="examples/zh/retro-futurism.jpg" width="180" alt="retro-futurism" /> |
| 高奢思辨杂志风<br />`luxury-editorial` | 瑞士国际主义网格风<br />`swiss-editorial` | 柔光毛玻璃界面风<br />`glassmorphism-ui` | 复古未来主义风<br />`retro-futurism` |
| <img src="examples/zh/risograph-zine.jpg" width="180" alt="risograph-zine" /> | <img src="examples/zh/graphic-brutalism.jpg" width="180" alt="graphic-brutalism" /> | <img src="examples/zh/torn-horizon-travel.jpg" width="180" alt="torn-horizon-travel" /> | <img src="examples/zh/masked-letter-window.jpg" width="180" alt="masked-letter-window" /> |
| 孔版油墨志风<br />`risograph-zine` | 粗野平面拼贴风<br />`graphic-brutalism` | 撕纸地平线画报风<br />`torn-horizon-travel` | 镂空字窗叙事风<br />`masked-letter-window` |
| <img src="examples/zh/envelope-card-suite.jpg" width="180" alt="envelope-card-suite" /> | <img src="examples/zh/cutout-layer-reveal.jpg" width="180" alt="cutout-layer-reveal" /> | <img src="examples/zh/polaroid-scrapbook.jpg" width="180" alt="polaroid-scrapbook" /> | <img src="examples/zh/botanical-stamp-pun.jpg" width="180" alt="botanical-stamp-pun" /> |
| 信封框景邀请函风<br />`envelope-card-suite` | 切纸翻层揭秘风<br />`cutout-layer-reveal` | 多层影像档案手账风<br />`polaroid-scrapbook` | 印章拼形极简风<br />`botanical-stamp-pun` |
| <img src="examples/zh/object-map-route.jpg" width="180" alt="object-map-route" /> | <img src="examples/zh/liquid-mineral-tech.jpg" width="180" alt="liquid-mineral-tech" /> | <img src="examples/zh/surreal-macro-scale.jpg" width="180" alt="surreal-macro-scale" /> | <img src="examples/zh/cinematic-contrast.jpg" width="180" alt="cinematic-contrast" /> |
| 物面画布叙事风<br />`object-map-route` | 暗调光影流体科技风<br />`liquid-mineral-tech` | 超现实微距尺度隐喻风<br />`surreal-macro-scale` | 电影双情绪叙事风<br />`cinematic-contrast` |
| <img src="examples/zh/gouache-storybook.jpg" width="180" alt="gouache-storybook" /> | <img src="examples/zh/tactile-clay-diorama.jpg" width="180" alt="tactile-clay-diorama" /> | <img src="examples/zh/narrative-scroll-paint.jpg" width="180" alt="narrative-scroll-paint" /> | <img src="examples/zh/ink-wash-editorial.jpg" width="180" alt="ink-wash-editorial" /> |
| 明亮水粉绘本风<br />`gouache-storybook` | 黏土微缩立体书风<br />`tactile-clay-diorama` | 留白描金长卷画报风<br />`narrative-scroll-paint` | 东方水墨留白风<br />`ink-wash-editorial` |
| <img src="examples/zh/magazine-type-layer.jpg" width="180" alt="magazine-type-layer" /> | <img src="examples/zh/quiet-window-luxury.jpg" width="180" alt="quiet-window-luxury" /> | <img src="examples/zh/editorial-hero-photo.jpg" width="180" alt="editorial-hero-photo" /> | <img src="examples/zh/retro-kraft-collage.jpg" width="180" alt="retro-kraft-collage" /> |
| 杂志巨字穿插摄影风<br />`magazine-type-layer` | 自然光留白高级风<br />`quiet-window-luxury` | 编辑型大主体商业摄影风<br />`editorial-hero-photo` | 复古纸张拼贴风<br />`retro-kraft-collage` |
| <img src="examples/zh/pop-burst-commercial.jpg" width="180" alt="pop-burst-commercial" /> | <img src="examples/zh/screenprint-silhouette.jpg" width="180" alt="screenprint-silhouette" /> | <img src="examples/zh/doodle-sticker-board.jpg" width="180" alt="doodle-sticker-board" /> | <img src="examples/zh/dark-brush-impact.jpg" width="180" alt="dark-brush-impact" /> |
| 高饱和波普爆炸风<br />`pop-burst-commercial` | 丝网版画剪影隐喻风<br />`screenprint-silhouette` | 手绘涂鸦贴纸风<br />`doodle-sticker-board` | 暗调笔刷冲击风<br />`dark-brush-impact` |

> 示例中的品牌、活动与展览名称均为虚构，仅作为 Skill 输出示意。

---

## 产物结构

```text
poster/{topic-slug}/
├── source-{slug}.md         # 原始输入
├── prompts/poster.md        # 最终组装的纯净生图 Prompt
├── poster_raw.png           # 贴合二维码/Logo 前的底图（仅通道 B 生成）
└── poster.png               # 渲染出的最终海报
```

完整工作流规范见 [`SKILL.md`](SKILL.md)、[`references/`](references/)（`style-index.md`、`art-direction.md`、`prompt-recipe.md`、`reference-assets.md` 与 32 张 `styles/*.md`）以及 [`scripts/composite_overlay.py`](scripts/composite_overlay.py)。

---

## 由 SummaGraph 开源 · 相关视觉 AI 工具

本开源 Skill 同样驱动 **[SummaGraph](https://www.summagraph.com/)** 线上海报引擎——一个专注海报与结构化信息图的双引擎视觉工作台：

- **[在线 AI 海报生成器](https://www.summagraph.com/poster)** — 无需配置命令行，直接在浏览器使用全部 32 种视觉语法风格。
- **[可编辑 AI 信息图工作室](https://www.summagraph.com/zh/editable-ai-infographic-generator)** — 把文章和报告转为可逐层改字、支持原生 PNG / PDF / SVG 导出的信息图（[免登录在线 SVG 试改沙盒](https://www.summagraph.com/zh/editable-ai-infographic-generator#try-editor)）。
- **[8 款 AI 信息图工具同文案实测报告](https://www.summagraph.com/best-ai-infographic-generators)** — 用同一篇 940 词财经长文盲测 8 款主流工具的零修图原始产出。
- **[SummaGraph Agent Skills 与 API 文档](https://www.summagraph.com/zh/agents)** — 将 Claude Code、Codex 与 Antigravity 接入 SummaGraph 视觉生成能力。

---

## 贡献

欢迎贡献新的去题材化视觉语法卡、Prompt 优化或评测案例：

1. Fork 仓库，创建 feature 分支并向 `main` 提交 PR。
2. 新增风格请遵循 `references/styles/<id>.md` 的三段式语法卡结构（**锁定基因 + 开放变量 + 触发锚词**），并同步登记到 `references/style-index.md`。
3. 所有规范文件保持纯 Markdown、不绑定具体生图后端。

---

## License

[MIT](LICENSE)
