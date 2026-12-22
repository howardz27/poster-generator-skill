# 设计师级海报 Skill

[English](README.md) · **中文** · [在线使用](https://www.summagraph.com/poster) · [安装](#安装)

把活动通知、产品文案或几句想法交给 Agent，就能制作海报。`poster-generator` 提供 **30 种通用风格**和 **44 种节日风格**，调用 Agent 已接入的生图工具，并保存原始需求、提示词和成图，方便后续修改。

![MiniMax H3 Image 生成的 30 张中文通用风格海报](examples/poster-grid-zh.jpg)

## 快速上手

安装后，直接向 Agent 描述需求，把需要印在海报上的文字写清楚。

```text
做一张 9:16 的中文新品发布海报，使用 glassmorphism-ui 风格。
主标题「LUMEN 2.0」
副标题「让界面如光般轻盈」
功能「实时光学折射 / 跨端组件同步 / 零代码动效时间轴」
底部「6月10日全球开放公测 · lumenofficial.dev」
```

不指定风格时，Agent 会根据主体、文案量、情绪和画幅推荐 3–4 种方案。也可以直接说「帮我自动选择」。如果风格和生图工具都需要选择，Agent 会合并询问一次。

## 设计思路与工作流程

![从提取文案、选择风格、设计画面、编写提示词到生图和视觉检查的六步流程](examples/architecture-zh.png)

- **风格与构图**。[风格卡](references/style-index.md)规定材质、字形和明暗关系。每次根据主题决定画面创意、配色、构图和装饰。例如，柔光毛玻璃风要求面板保持正视，让光带在玻璃背后弯曲和折射。
- **文案与排版**。Agent 把设计要求和需要上图的文字分开，为每段文案安排位置和字号。制作英文海报时，提示词可以用中文描述画面，上图文字保留英文原文。
- **缩略图和原图检查**。把同一张成图缩小看主体和标题，放大核对文案、材质和参考图。缩略图检查不会额外生图。发现需要重新生成的问题时，默认修改提示词后再生成一次。若只是二维码或 Logo 的位置有误，重新贴合即可。

[工作流规范](SKILL.md) · [设计规则](references/art-direction.md) · [提示词结构](references/prompt-recipe.md) · [可编辑流程图](examples/architecture-zh.drawio)

<a id="general-styles"></a>

## 通用风格（30 种）

以下 30 张中文示例由 Pi Agent 和 DeepSeek V4.1 Flash 编写提示词，使用 **MiniMax H3 Image** 按 9:16 竖幅生成。[英文示例](README.md#general-styles)使用 **GPT-Image**。点击风格 ID 可查看对应设计规则。

|  |  |  |  |  |
|:-:|:-:|:-:|:-:|:-:|
| <img src="examples/zh/kinetic-action-type.jpg" width="160" alt="kinetic-action-type" /> | <img src="examples/zh/inflatable-transparent-pop.jpg" width="160" alt="inflatable-transparent-pop" /> | <img src="examples/zh/watercolor-field-notes.jpg" width="160" alt="watercolor-field-notes" /> | <img src="examples/zh/japanese-ma-minimal.jpg" width="160" alt="japanese-ma-minimal" /> | <img src="examples/zh/luxury-editorial.jpg" width="160" alt="luxury-editorial" /> |
| 动感巨字景深摄影风<br />[`kinetic-action-type`](references/styles/kinetic-action-type.md) | 透明充气波普展风<br />[`inflatable-transparent-pop`](references/styles/inflatable-transparent-pop.md) | 水彩博物手记风<br />[`watercolor-field-notes`](references/styles/watercolor-field-notes.md) | 日式留白禅意风<br />[`japanese-ma-minimal`](references/styles/japanese-ma-minimal.md) | 高奢思辨杂志风<br />[`luxury-editorial`](references/styles/luxury-editorial.md) |
| <img src="examples/zh/glassmorphism-ui.jpg" width="160" alt="glassmorphism-ui" /> | <img src="examples/zh/retro-futurism.jpg" width="160" alt="retro-futurism" /> | <img src="examples/zh/risograph-zine.jpg" width="160" alt="risograph-zine" /> | <img src="examples/zh/graphic-brutalism.jpg" width="160" alt="graphic-brutalism" /> | <img src="examples/zh/torn-horizon-travel.jpg" width="160" alt="torn-horizon-travel" /> |
| 柔光毛玻璃界面风<br />[`glassmorphism-ui`](references/styles/glassmorphism-ui.md) | 复古未来主义风<br />[`retro-futurism`](references/styles/retro-futurism.md) | 孔版油墨志风<br />[`risograph-zine`](references/styles/risograph-zine.md) | 粗野平面拼贴风<br />[`graphic-brutalism`](references/styles/graphic-brutalism.md) | 撕纸地平线画报风<br />[`torn-horizon-travel`](references/styles/torn-horizon-travel.md) |
| <img src="examples/zh/masked-letter-window.jpg" width="160" alt="masked-letter-window" /> | <img src="examples/zh/envelope-card-suite.jpg" width="160" alt="envelope-card-suite" /> | <img src="examples/zh/cutout-layer-reveal.jpg" width="160" alt="cutout-layer-reveal" /> | <img src="examples/zh/botanical-stamp-pun.jpg" width="160" alt="botanical-stamp-pun" /> | <img src="examples/zh/object-map-route.jpg" width="160" alt="object-map-route" /> |
| 镂空字窗叙事风<br />[`masked-letter-window`](references/styles/masked-letter-window.md) | 信封框景邀请函风<br />[`envelope-card-suite`](references/styles/envelope-card-suite.md) | 切纸翻层揭秘风<br />[`cutout-layer-reveal`](references/styles/cutout-layer-reveal.md) | 印章拼形极简风<br />[`botanical-stamp-pun`](references/styles/botanical-stamp-pun.md) | 物面画布叙事风<br />[`object-map-route`](references/styles/object-map-route.md) |
| <img src="examples/zh/liquid-mineral-tech.jpg" width="160" alt="liquid-mineral-tech" /> | <img src="examples/zh/surreal-macro-scale.jpg" width="160" alt="surreal-macro-scale" /> | <img src="examples/zh/cinematic-contrast.jpg" width="160" alt="cinematic-contrast" /> | <img src="examples/zh/gouache-storybook.jpg" width="160" alt="gouache-storybook" /> | <img src="examples/zh/tactile-clay-diorama.jpg" width="160" alt="tactile-clay-diorama" /> |
| 暗调光影流体科技风<br />[`liquid-mineral-tech`](references/styles/liquid-mineral-tech.md) | 超现实微距尺度隐喻风<br />[`surreal-macro-scale`](references/styles/surreal-macro-scale.md) | 电影双情绪叙事风<br />[`cinematic-contrast`](references/styles/cinematic-contrast.md) | 明亮水粉绘本风<br />[`gouache-storybook`](references/styles/gouache-storybook.md) | 黏土微缩立体书风<br />[`tactile-clay-diorama`](references/styles/tactile-clay-diorama.md) |
| <img src="examples/zh/narrative-scroll-paint.jpg" width="160" alt="narrative-scroll-paint" /> | <img src="examples/zh/ink-wash-editorial.jpg" width="160" alt="ink-wash-editorial" /> | <img src="examples/zh/magazine-type-layer.jpg" width="160" alt="magazine-type-layer" /> | <img src="examples/zh/quiet-window-luxury.jpg" width="160" alt="quiet-window-luxury" /> | <img src="examples/zh/editorial-hero-photo.jpg" width="160" alt="editorial-hero-photo" /> |
| 留白描金长卷画报风<br />[`narrative-scroll-paint`](references/styles/narrative-scroll-paint.md) | 东方水墨留白风<br />[`ink-wash-editorial`](references/styles/ink-wash-editorial.md) | 杂志巨字穿插摄影风<br />[`magazine-type-layer`](references/styles/magazine-type-layer.md) | 自然光留白高级风<br />[`quiet-window-luxury`](references/styles/quiet-window-luxury.md) | 编辑型大主体商业摄影风<br />[`editorial-hero-photo`](references/styles/editorial-hero-photo.md) |
| <img src="examples/zh/retro-kraft-collage.jpg" width="160" alt="retro-kraft-collage" /> | <img src="examples/zh/pop-burst-commercial.jpg" width="160" alt="pop-burst-commercial" /> | <img src="examples/zh/screenprint-silhouette.jpg" width="160" alt="screenprint-silhouette" /> | <img src="examples/zh/doodle-sticker-board.jpg" width="160" alt="doodle-sticker-board" /> | <img src="examples/zh/dark-brush-impact.jpg" width="160" alt="dark-brush-impact" /> |
| 复古纸张拼贴风<br />[`retro-kraft-collage`](references/styles/retro-kraft-collage.md) | 高饱和波普爆炸风<br />[`pop-burst-commercial`](references/styles/pop-burst-commercial.md) | 丝网版画剪影隐喻风<br />[`screenprint-silhouette`](references/styles/screenprint-silhouette.md) | 手绘涂鸦贴纸风<br />[`doodle-sticker-board`](references/styles/doodle-sticker-board.md) | 暗调笔刷冲击风<br />[`dark-brush-impact`](references/styles/dark-brush-impact.md) |

示例文案仅用于展示效果。正式发布前请核对名称、日期、价格和小字。可在[四模型对比画廊](https://howardz27.github.io/poster-generator-skill/)中比较 H3 Image、GPT-Image、Seedream 5.0 Flash 和 Seedream 5.5 的出图效果。

## 节日海报风格（44 种）

点击拼图放大查看风格 ID，点击节日名称查看风格说明。中文样张由 MiniMax H3 Image 生成。[查看精选示例](examples/festival-sampler.jpg)

|  |  |
|:--:|:--:|
| <a href="examples/festivals/christmas.jpg"><img src="examples/festivals/christmas.jpg" width="222" alt="圣诞海报的 10 种风格" /></a><br />[**圣诞**](references/festivals/christmas.md) · 10 种 | <a href="examples/festivals/new-year.jpg"><img src="examples/festivals/new-year.jpg" width="222" alt="元旦与跨年海报的 10 种风格" /></a><br />[**元旦与跨年**](references/festivals/new-year.md) · 10 种 |
| <a href="examples/festivals/spring-festival.jpg"><img src="examples/festivals/spring-festival.jpg" width="310" alt="春节海报的 14 种风格" /></a><br />[**春节**](references/festivals/spring-festival.md) · 14 种 | <a href="examples/festivals/valentine.jpg"><img src="examples/festivals/valentine.jpg" width="222" alt="情人节海报的 10 种风格" /></a><br />[**情人节**](references/festivals/valentine.md) · 10 种 |

```text
做一张圣诞市集海报，自动选风格。文案为「松林冬日圣诞市集」「手作礼物、肉桂卷与热红酒」「免费入场」。
--festival new-year --style ny-firework-city --aspect 9:16 新年交响音乐会
--festival spring-festival --style cny-scroll-lantern 岁朝千灯夜
--style val-cinema-still 今夜别急着告别 · 情人节露天放映
```

指定风格 ID 时优先采用该风格。未指定时，年夜饭、除夕归入春节，元旦、跨年倒计时归入公历新年。仅出现日期、音乐节或其他节日时使用通用库。也可以只让 Agent 列出[节日风格目录](references/festivals/index.md)，无需生图。

### 自动确定迎新年份和春节生肖

没给年份时，Agent 会读取当地日期。普通元旦贺图在 1 月 1–3 日默认用当年，之后面向下次元旦。春节贺图从节前到正月十五使用该次春节的生肖，正月十六起面向下一次春节。跨年夜的活动日期和要迎接的年份分开处理。

拜年贺图默认印一次年份。只指定生肖时不猜年份。要求「只印原文」或「不要年份」时，仍可按目标春节画生肖。商品海报、菜单和场次通知优先展示你提供的信息。[离线计算脚本](scripts/festival_year.py)使用 Python 3.8 及以上版本，内置 2020–2050 年的春节日期。其他日期及年份与生肖冲突时的处理方式见[时效规则](references/festivals/timing.md)。

```text
帮我做一张春节拜年海报，主标题「新春大吉」，副标题「万事顺意」，自动选择风格。
--style cny-zodiac-lantern 春节灯会，画当年生肖灯，不印年份，只写「灯火迎春」。
--style ny-flip-type 跨年贺图，以即将到来的年份为主视觉。
```

### 春节生肖海报

书法拜年可以选水墨风格「墨跃新岁」（`cny-ink-zodiac`）。制作民俗贺卡、灯会海报、亲子礼物或品牌贺图时，可参考下方的剪纸、灯彩、泥塑和金箔示例。

![MiniMax H3 Image 生成的四张 2027 羊年海报，依次为剪纸、灯彩、泥塑和金箔](examples/festivals/spring-zodiac.jpg)

这些样张未指定年份和生肖，Skill 根据生成时的当地日期选用了 **2027 羊年**。点击风格 ID 查看单张大图。

| 风格 | 海报 | 适合场景 |
|---|---|---|
| 一剪迎春 | [`cny-zodiac-cutpaper`](examples/festivals/zodiac/zh/cny-zodiac-cutpaper.jpg) | 民俗贺卡、剪纸窗花 |
| 生肖灯彩 | [`cny-zodiac-lantern`](examples/festivals/zodiac/zh/cny-zodiac-lantern.jpg) | 灯会、城市夜游 |
| 泥塑报喜 | [`cny-zodiac-clay`](examples/festivals/zodiac/zh/cny-zodiac-clay.jpg) | 亲子拜年、新春礼物 |
| 金箔藏形 | [`cny-zodiac-foil`](examples/festivals/zodiac/zh/cny-zodiac-foil.jpg) | 品牌贺岁、商务礼盒 |

[对比 GPT-Image 英文样张](examples/festivals/spring-zodiac-en.jpg)。

## 参考图支持

附上图片并说明各自的用途。Agent 根据[参考图处理规则](references/reference-assets.md)分两种方式处理，同一张海报可以同时使用两种方式。

- **商品图、人物照、实景图和构图参考**交给支持参考图的生图工具。出图后需对照原图检查人物相貌、商品轮廓和标签细节。
- **二维码和需要原样保留的 Logo** 不传给生图模型。生图时预留位置，再用[内置脚本](scripts/composite_overlay.py)把原始素材贴到底图上。

前两组示例中的二维码指向 [SummaGraph](https://www.summagraph.com/)，可打开大图扫码。

| 场景与输入素材 | 中文 · H3 Image | 英文 · GPT-Image |
|---|:-:|:-:|
| **1. 商品图（图生图）+ 真实二维码**<br />`editorial-hero-photo`<br /><br /><img src="examples/ref-cases/assets/coffee_tin.jpg" width="110" alt="商品图" /> <img src="examples/ref-cases/assets/qr-summagraph.png" width="110" alt="summagraph.com 二维码" /><br /><sub>商品图用于生成罐身，二维码在出图后贴入右下角。</sub> | <img src="examples/ref-cases/case1-product-qr-zh.jpg" width="200" alt="商品图+二维码 中文" /> | <img src="examples/ref-cases/case1-product-qr-en.jpg" width="200" alt="商品图+二维码 英文" /> |
| **2. 纯文本底图 + 严格品牌 Logo + 真实二维码**<br />`luxury-editorial`<br /><br /><img src="examples/ref-cases/assets/logo_atelier_dark.png" width="140" alt="品牌 Logo" /><br /><img src="examples/ref-cases/assets/qr-summagraph.png" width="110" alt="summagraph.com 二维码" /><br /><sub>底图由文字生成，左上角贴入原版 Logo，右下角贴入二维码。</sub> | <img src="examples/ref-cases/case2-logo-qr-pure-zh.jpg" width="200" alt="Logo+二维码 中文" /> | <img src="examples/ref-cases/case2-logo-qr-pure-en.jpg" width="200" alt="Logo+二维码 英文" /> |
| **3. 人物肖像照（图生图）+ 严格品牌 Logo**<br />`magazine-type-layer`<br /><br /><img src="examples/ref-cases/assets/speaker_portrait.jpg" width="110" alt="主讲人肖像" /><br /><img src="examples/ref-cases/assets/logo_atelier_dark.png" width="140" alt="品牌 Logo" /><br /><sub>用讲者照片生成主视觉，再将原版 Logo 贴到左下角。</sub> | <img src="examples/ref-cases/case3-portrait-logo-zh.jpg" width="200" alt="人物肖像+Logo 中文" /> | <img src="examples/ref-cases/case3-portrait-logo-en.jpg" width="200" alt="人物肖像+Logo 英文" /> |

## 环境要求

- Agent 需能读取 Skill 和查看图片。生成海报需接入至少一种生图工具。没有生图工具时，仍可保存提示词供外部使用。
- 使用商品、人物、实景或构图参考时，需选择支持图片输入的生图工具。
- 贴合二维码或原版 Logo 需要 Python 3.8 及以上版本和 Pillow，可运行 `python3 -m pip install "Pillow>=9.1"`。可选装 `opencv-python` 自动识别二维码。发布前请用最终导出图核验扫码结果。

## 安装

已安装 Node.js 时，可通过 Skills CLI 安装。

```bash
npx skills add howardz27/poster-generator-skill
```

<details>
<summary>展开查看 Codex、Claude Code、Pi 等客户端的手动安装方法</summary>

将仓库克隆到客户端读取的技能目录。全局或项目级安装任选一种即可。

| 客户端 | 全局安装路径 | 项目级路径 |
|---|---|---|
| Codex 及兼容客户端 | `~/.agents/skills/poster-generator` | `.agents/skills/poster-generator` |
| Claude Code | `~/.claude/skills/poster-generator` | `.claude/skills/poster-generator` |
| Pi | `~/.pi/agent/skills/poster-generator` | `.pi/skills/poster-generator` |
| [Antigravity](https://antigravity.google/docs/skills/) | `~/.gemini/config/skills/poster-generator` | `.agents/skills/poster-generator` |

```bash
git clone https://github.com/howardz27/poster-generator-skill.git ~/.agents/skills/poster-generator
```

Pi 也可以用 `pi --skill ./poster-generator-skill` 指定本地仓库目录。如果客户端没有发现新技能，可重新开启会话。

</details>

## 调用与参数

直接描述需求即可。也可在 Codex 中使用 `$poster-generator`，在 Claude Code 中使用 `/poster-generator`。下列可选参数写在发给 Agent 的消息里。

| 参数 | 用法 |
|---|---|
| `--style` | 指定[通用风格](references/style-index.md)或[节日风格](references/festivals/index.md)的 ID。 |
| `--festival` | 可选 `christmas`、`new-year`、`spring-festival`、`valentine`。 |
| `--aspect` | 默认 `3:4`，也可用 `9:16`、`2:3`、`4:5`、`1:1`、`16:9`。实际输出取生图工具支持的相近尺寸。 |
| `--lang` | 默认跟随输入语言，可指定 `zh`、`en` 等目标语言。 |
| `--backend` | 指定 Agent 已接入的生图工具或模型。示例所用模型均为可选项。 |
| `--ref` | 传入图片路径，也可直接附图。 |

可在项目目录或用户主目录下的 `.baoyu-skills/poster-generator/EXTEND.md` 中保存偏好，项目设置优先。

## 输出文件

```text
poster/{topic-slug}/
├── source-{slug}.md       # 原始需求
├── prompts/poster.md      # 生图提示词
├── poster_raw.png         # 仅在贴合二维码或原版 Logo 时保留底图
└── poster.png             # 最终海报
```

若触发重新生成，保留两版图片及对应提示词，方便比较。

## SummaGraph 相关工具

[在线海报生成器](https://www.summagraph.com/poster) · [可编辑信息图工作室](https://www.summagraph.com/zh/editable-ai-infographic-generator) · [信息图工具对比](https://www.summagraph.com/best-ai-infographic-generators) · [Agent Skills 与 API](https://www.summagraph.com/zh/agents)

## 贡献

欢迎向 `main` 提交 PR。提交通用风格时，在 `references/styles/<id>.md` 中写明锁定基因、开放变量和触发锚词，并登记到[风格索引](references/style-index.md)。提交节日风格时，请同时维护对应节日文件和[节日索引](references/festivals/index.md)。请使用 Markdown 编写规则，保持对不同生图模型的兼容性，附上测试文案，并按需更新中英文示例。

## 许可证

[MIT](LICENSE)
