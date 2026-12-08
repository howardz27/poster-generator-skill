# 设计师级海报 Skill

[English](README.md) · **中文**

- **在线使用**：[https://www.summagraph.com/poster](https://www.summagraph.com/poster)
- **32 风格 9:16 端到端效果对比（MiniMax H3 vs GPT-Image）**：[中文对比页](https://howardz27.github.io/poster-generator-skill/) · [English Comparison](https://howardz27.github.io/poster-generator-skill/en.html)

一个海报生成 **Agent Skill**，基于**「纯文本驱动 + 基因与变量分离」**视觉语法架构，把任意形式的文本转化为生产级、设计师水准的海报。

![32 种海报风格，使用 GPT-Image 生成，按 4 行 8 列网格排列](examples/poster-grid-zh.jpg)

输入文本可以是整理好的结构化信息，也可以是随手写的一段活动通知或产品文案——Skill 会自动提炼信息层级、匹配 **32 张去题材化视觉语法卡**之一、为当前主题现场重新设计视觉变量（设计装置、主题色盘、构图骨架、装饰克制）、组装高精度生图 Prompt，并调用宿主 Agent 已具备的生图工具完成渲染与视觉自检。

---

## 当前版本更新内容（v2.0 架构重构）

- **升级为纯文本驱动范式（零内置参考图）**：彻底摒弃旧版参考图迁移方案，避免第三方版权风控拦截、模板重复感与跨画幅变形，原生适配任意竖版/横版比例。
- **基因与变量分离 + 32 张精简语法卡**：重构并清理了旧版 20 套风格与 15 套静态构图模板，沉淀出 **32 张去题材化视觉语法卡**（`references/styles/*.md`）。每张卡统一采用极简三段式结构（**锁定基因 + 开放变量（每次按主题重新设计）+ 触发锚词**），只锁材质工艺与字形骨架，全面释放跨题材创作力。
- **双生图模型全量端到端验证**：同一份 Skill + 同一冷启动 Agent（`pi + DeepSeek v4.1 Flash`）已在 **GPT-Image（64/64）** 与 **MiniMax H3（64/64）** 上完成全部 32 风格中英文 9:16 实测——[点击查看四列完整横评页](https://howardz27.github.io/poster-generator-skill/)。
- **原生排版与工艺防跑偏升级**：强化逐字文案映射、禁止凭空添加二维码/水印/按钮，针对纸张质感（消除多余折痕/褶皱）、满幅出血构图与前景压字景深做了系统性调优。

---

## 方案思路与流程图

```mermaid
flowchart TD
    A["用户原始输入 / 任意文本"] --> B["Step 1 · 内容提炼<br/>提取主副标题、必显信息、目标语言与画幅比例"]
    B --> C["Step 2 · 选择视觉语法卡<br/>从 32 张去题材化风格卡中选定 1 张<br/>(references/style-index.md → styles/&lt;id&gt;.md)"]
    C --> D["锁定基因（Style Genes）<br/>锁死媒介材质、印刷/光影工艺、<br/>字体骨架、对比法则与去题材化触发锚词"]
    C --> E["开放变量（每次按主题重新设计）<br/>按 references/art-direction.md 现场决断：<br/>① 设计装置 · ② 主题色盘<br/>③ 构图骨架 · ④ 装饰克制"]
    D --> F["Step 3 · 组装纯文本生图 Prompt<br/>(references/prompt-recipe.md)<br/>风格定调 + 场景工艺 + 逐字文案表 + 防乱码护栏"]
    E --> F
    F --> G["Step 4 · 原生直出渲染<br/>调用宿主 Agent 任意生图后端（GPT-Image / MiniMax H3 / Seedream）"]
    G --> H["Step 5 · 视觉 QA 自检<br/>检查中英文准确性、字图遮挡、纸面质感与满幅出血"]
    H -- "发现瑕疵 → 针对性修正" --> F
    H -- "质检通过" --> I["交付最终海报（poster.png）"]
```

---

## 特性

- **32 种去题材化视觉语法风格** —— 覆盖商业冲击、现代主义与编辑、科技与未来界面、东方留白与水彩、路径指南与手账、概念隐喻与手作 6 大风格家族。
- **纯文本、生图模型无关** —— 不绑定单一模型，在 **GPT-Image**、**MiniMax H3**、**Seedream** 等主流生图后端上均能稳定发挥高水准。
- **原生高密度中英文排版** —— 由生图模型原生渲染全部标题、副标、列表与日期，无需后期代码贴字。
- **全比例原生自适应** —— 原生支持 `9:16`、`3:4`、`2:3`、`4:5`、`1:1`、`16:9`。
- **完整可复盘链路** —— 自动保留 `source-*.md -> prompts/poster.md -> poster.png`，方便复盘与微调。

---

## 环境要求

**宿主 Agent 必须能调用至少一种图像生成能力**（如 GPT-Image、MiniMax H3、Seedream 或任意生图 Skill / MCP 工具）。

---

## 在 Claude Code 中使用

### 1. 安装

```bash
git clone https://github.com/howardz27/poster-generator-skill.git \
  ~/.claude/skills/poster-generator
```

确保 Claude Code 已接入生图 Skill 或工具，重启后即可发现。

### 2. 调用

```text
/poster-generator 帮我做一张这个活动的 9:16 竖版中文海报
举办时间：2026年6月26日-6月28日
...
```

可在自然语言中直接指定**风格 ID**（见下文 32 种）、**画幅比例**与**语言**；不指定时 Skill 会自动根据内容基调推荐匹配风格。

---

## 在 Codex 中使用

### 1. 安装

```bash
git clone https://github.com/howardz27/poster-generator-skill.git \
  ~/.agents/skills/poster-generator
```

### 2. 调用

```text
$poster-generator 帮我把下面这段文字做成一张 9:16 竖版中文海报，保持时间地点准确。
（粘贴内容）
```

---

## 风格列表（共 32 种）

以下全部示例均为 **GPT-Image 端到端生成的 9:16 中文成品**（`pi + DeepSeek v4.1 Flash + poster-generator skill`）。如需查看每个风格的**原始 Query、Skill 产出的完整 Prompt 以及 MiniMax H3 vs GPT-Image 同屏效果对比**，请访问 **[在线四列对比页（中文版）](https://howardz27.github.io/poster-generator-skill/)** 或 **[English Comparison](https://howardz27.github.io/poster-generator-skill/en.html)**。

|  |  |  |  |
|:-:|:-:|:-:|:-:|
| <img src="examples/zh/dark-brush-impact.jpg" width="180" alt="dark-brush-impact" /> | <img src="examples/zh/doodle-sticker-board.jpg" width="180" alt="doodle-sticker-board" /> | <img src="examples/zh/screenprint-silhouette.jpg" width="180" alt="screenprint-silhouette" /> | <img src="examples/zh/pop-burst-commercial.jpg" width="180" alt="pop-burst-commercial" /> |
| 暗调笔刷冲击风<br />`dark-brush-impact` | 手绘涂鸦贴纸风<br />`doodle-sticker-board` | 丝网版画剪影隐喻风<br />`screenprint-silhouette` | 高饱和波普爆炸风<br />`pop-burst-commercial` |
| <img src="examples/zh/retro-kraft-collage.jpg" width="180" alt="retro-kraft-collage" /> | <img src="examples/zh/editorial-hero-photo.jpg" width="180" alt="editorial-hero-photo" /> | <img src="examples/zh/quiet-window-luxury.jpg" width="180" alt="quiet-window-luxury" /> | <img src="examples/zh/magazine-type-layer.jpg" width="180" alt="magazine-type-layer" /> |
| 复古纸张拼贴风<br />`retro-kraft-collage` | 编辑型大主体商业摄影风<br />`editorial-hero-photo` | 自然光留白高级风<br />`quiet-window-luxury` | 杂志巨字穿插摄影风<br />`magazine-type-layer` |
| <img src="examples/zh/ink-wash-editorial.jpg" width="180" alt="ink-wash-editorial" /> | <img src="examples/zh/narrative-scroll-paint.jpg" width="180" alt="narrative-scroll-paint" /> | <img src="examples/zh/tactile-clay-diorama.jpg" width="180" alt="tactile-clay-diorama" /> | <img src="examples/zh/gouache-storybook.jpg" width="180" alt="gouache-storybook" /> |
| 东方水墨留白风<br />`ink-wash-editorial` | 留白描金长卷画报风<br />`narrative-scroll-paint` | 黏土微缩立体书风<br />`tactile-clay-diorama` | 明亮水粉绘本风<br />`gouache-storybook` |
| <img src="examples/zh/cinematic-contrast.jpg" width="180" alt="cinematic-contrast" /> | <img src="examples/zh/surreal-macro-scale.jpg" width="180" alt="surreal-macro-scale" /> | <img src="examples/zh/liquid-mineral-tech.jpg" width="180" alt="liquid-mineral-tech" /> | <img src="examples/zh/object-map-route.jpg" width="180" alt="object-map-route" /> |
| 电影双情绪叙事风<br />`cinematic-contrast` | 超现实微距尺度隐喻风<br />`surreal-macro-scale` | 暗调光影流体科技风<br />`liquid-mineral-tech` | 物面画布叙事风<br />`object-map-route` |
| <img src="examples/zh/botanical-stamp-pun.jpg" width="180" alt="botanical-stamp-pun" /> | <img src="examples/zh/polaroid-scrapbook.jpg" width="180" alt="polaroid-scrapbook" /> | <img src="examples/zh/cutout-layer-reveal.jpg" width="180" alt="cutout-layer-reveal" /> | <img src="examples/zh/envelope-card-suite.jpg" width="180" alt="envelope-card-suite" /> |
| 印章拼形极简风<br />`botanical-stamp-pun` | 多层影像档案手账风<br />`polaroid-scrapbook` | 切纸翻层揭秘风<br />`cutout-layer-reveal` | 信封框景邀请函风<br />`envelope-card-suite` |
| <img src="examples/zh/masked-letter-window.jpg" width="180" alt="masked-letter-window" /> | <img src="examples/zh/torn-horizon-travel.jpg" width="180" alt="torn-horizon-travel" /> | <img src="examples/zh/graphic-brutalism.jpg" width="180" alt="graphic-brutalism" /> | <img src="examples/zh/risograph-zine.jpg" width="180" alt="risograph-zine" /> |
| 镂空字窗叙事风<br />`masked-letter-window` | 撕纸地平线画报风<br />`torn-horizon-travel` | 粗野平面拼贴风<br />`graphic-brutalism` | 孔版油墨志风<br />`risograph-zine` |
| <img src="examples/zh/retro-futurism.jpg" width="180" alt="retro-futurism" /> | <img src="examples/zh/glassmorphism-ui.jpg" width="180" alt="glassmorphism-ui" /> | <img src="examples/zh/swiss-editorial.jpg" width="180" alt="swiss-editorial" /> | <img src="examples/zh/luxury-editorial.jpg" width="180" alt="luxury-editorial" /> |
| 复古未来主义风<br />`retro-futurism` | 柔光毛玻璃界面风<br />`glassmorphism-ui` | 瑞士国际主义网格风<br />`swiss-editorial` | 高奢思辨杂志风<br />`luxury-editorial` |
| <img src="examples/zh/japanese-ma-minimal.jpg" width="180" alt="japanese-ma-minimal" /> | <img src="examples/zh/watercolor-field-notes.jpg" width="180" alt="watercolor-field-notes" /> | <img src="examples/zh/inflatable-transparent-pop.jpg" width="180" alt="inflatable-transparent-pop" /> | <img src="examples/zh/kinetic-action-type.jpg" width="180" alt="kinetic-action-type" /> |
| 日式留白禅意风<br />`japanese-ma-minimal` | 水彩博物手记风<br />`watercolor-field-notes` | 透明充气波普展风<br />`inflatable-transparent-pop` | 动感巨字景深摄影风<br />`kinetic-action-type` |

> 示例中的品牌、活动与展览名称均为虚构，仅作为 Skill 输出示意。

---

## 产物结构

```text
poster/{topic-slug}/
├── source-{slug}.md         # 原始输入
├── prompts/poster.md        # 最终组装的纯文本生图 Prompt
└── poster.png               # 渲染出的最终海报
```

完整工作流规范见 [`SKILL.md`](SKILL.md) 与 [`references/`](references/)（`style-index.md`、`art-direction.md`、`prompt-recipe.md` 与 32 张 `styles/*.md`）。

---

## 贡献

欢迎贡献新的去题材化视觉语法卡、Prompt 优化或评测案例：

1. Fork 仓库，创建 feature 分支并向 `main` 提交 PR。
2. 新增风格请遵循 `references/styles/<id>.md` 的三段式语法卡结构（**锁定基因 + 开放变量 + 触发锚词**），并同步登记到 `references/style-index.md`。
3. 所有规范文件保持纯 Markdown、不绑定具体生图后端。

---

## License

[MIT](LICENSE)
