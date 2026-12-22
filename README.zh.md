# 设计师级海报 Skill

[English](README.md) · **中文** · [在线使用](https://www.summagraph.com/poster) · [安装和使用](#安装和使用)

把活动通知、产品文案或几句想法交给 Agent，就能制作海报。`poster-generator` 提供 **30 种通用风格**和 **44 种节日风格**，每种风格都经过精心调试，不同性能的生图模型都可稳定产出优秀的效果。

![MiniMax H3 Image 生成的 30 张中文通用风格海报](examples/poster-grid-zh.jpg)

- **按主题推荐风格**，给出 3–4 种选择。也可以直接告诉 Agent 你喜欢哪款样张，或让它自动选。
- **同一场活动，多种版面**。手机竖版、社交平台方图、大屏横版都能做。支持中文、英文等多种语言。
- **使用自己的素材**，把商品照、人物照或场景图与原版 Logo、可扫码的二维码放在同一张海报上。
- **保留海报、原始需求和提示词**，方便改文案、换风格或对比不同版本。

<a id="general-styles"></a>

## 通用海报风格（30 种）

运动赛事可以用动感巨字突出速度，茶饮新品可以用自然光和留白衬托质感，亲子活动可以用黏土微缩场景讲故事。选定风格后，配色和构图会随主题、文案和画幅调整。

上方是 **MiniMax H3 Image** 生成的中文海报。可以对照 [GPT-Image 英文海报](README.md#general-styles)看同一风格的中英文排版，也可以在[对比画廊](https://howardz27.github.io/poster-generator-skill/)里查看这两款模型与 Seedream 5.0 Flash、Seedream 5.5 的出图效果。

<details>
<summary>展开查看 30 张中文海报和可直接使用的风格 ID</summary>

|  |  |  |  |  |
|:-:|:-:|:-:|:-:|:-:|
| <img src="examples/zh/kinetic-action-type.jpg" width="160" alt="kinetic-action-type" /> | <img src="examples/zh/inflatable-transparent-pop.jpg" width="160" alt="inflatable-transparent-pop" /> | <img src="examples/zh/watercolor-field-notes.jpg" width="160" alt="watercolor-field-notes" /> | <img src="examples/zh/japanese-ma-minimal.jpg" width="160" alt="japanese-ma-minimal" /> | <img src="examples/zh/luxury-editorial.jpg" width="160" alt="luxury-editorial" /> |
| 动感巨字景深摄影风<br />`kinetic-action-type` | 透明充气波普展风<br />`inflatable-transparent-pop` | 水彩博物手记风<br />`watercolor-field-notes` | 日式留白禅意风<br />`japanese-ma-minimal` | 高奢思辨杂志风<br />`luxury-editorial` |
| <img src="examples/zh/glassmorphism-ui.jpg" width="160" alt="glassmorphism-ui" /> | <img src="examples/zh/retro-futurism.jpg" width="160" alt="retro-futurism" /> | <img src="examples/zh/risograph-zine.jpg" width="160" alt="risograph-zine" /> | <img src="examples/zh/graphic-brutalism.jpg" width="160" alt="graphic-brutalism" /> | <img src="examples/zh/torn-horizon-travel.jpg" width="160" alt="torn-horizon-travel" /> |
| 柔光毛玻璃界面风<br />`glassmorphism-ui` | 复古未来主义风<br />`retro-futurism` | 孔版油墨志风<br />`risograph-zine` | 粗野平面拼贴风<br />`graphic-brutalism` | 撕纸地平线画报风<br />`torn-horizon-travel` |
| <img src="examples/zh/masked-letter-window.jpg" width="160" alt="masked-letter-window" /> | <img src="examples/zh/envelope-card-suite.jpg" width="160" alt="envelope-card-suite" /> | <img src="examples/zh/cutout-layer-reveal.jpg" width="160" alt="cutout-layer-reveal" /> | <img src="examples/zh/botanical-stamp-pun.jpg" width="160" alt="botanical-stamp-pun" /> | <img src="examples/zh/object-map-route.jpg" width="160" alt="object-map-route" /> |
| 镂空字窗叙事风<br />`masked-letter-window` | 信封框景邀请函风<br />`envelope-card-suite` | 切纸翻层揭秘风<br />`cutout-layer-reveal` | 印章拼形极简风<br />`botanical-stamp-pun` | 物面画布叙事风<br />`object-map-route` |
| <img src="examples/zh/liquid-mineral-tech.jpg" width="160" alt="liquid-mineral-tech" /> | <img src="examples/zh/surreal-macro-scale.jpg" width="160" alt="surreal-macro-scale" /> | <img src="examples/zh/cinematic-contrast.jpg" width="160" alt="cinematic-contrast" /> | <img src="examples/zh/gouache-storybook.jpg" width="160" alt="gouache-storybook" /> | <img src="examples/zh/tactile-clay-diorama.jpg" width="160" alt="tactile-clay-diorama" /> |
| 暗调光影流体科技风<br />`liquid-mineral-tech` | 超现实微距尺度隐喻风<br />`surreal-macro-scale` | 电影双情绪叙事风<br />`cinematic-contrast` | 明亮水粉绘本风<br />`gouache-storybook` | 黏土微缩立体书风<br />`tactile-clay-diorama` |
| <img src="examples/zh/narrative-scroll-paint.jpg" width="160" alt="narrative-scroll-paint" /> | <img src="examples/zh/ink-wash-editorial.jpg" width="160" alt="ink-wash-editorial" /> | <img src="examples/zh/magazine-type-layer.jpg" width="160" alt="magazine-type-layer" /> | <img src="examples/zh/quiet-window-luxury.jpg" width="160" alt="quiet-window-luxury" /> | <img src="examples/zh/editorial-hero-photo.jpg" width="160" alt="editorial-hero-photo" /> |
| 留白描金长卷画报风<br />`narrative-scroll-paint` | 东方水墨留白风<br />`ink-wash-editorial` | 杂志巨字穿插摄影风<br />`magazine-type-layer` | 自然光留白高级风<br />`quiet-window-luxury` | 编辑型大主体商业摄影风<br />`editorial-hero-photo` |
| <img src="examples/zh/retro-kraft-collage.jpg" width="160" alt="retro-kraft-collage" /> | <img src="examples/zh/pop-burst-commercial.jpg" width="160" alt="pop-burst-commercial" /> | <img src="examples/zh/screenprint-silhouette.jpg" width="160" alt="screenprint-silhouette" /> | <img src="examples/zh/doodle-sticker-board.jpg" width="160" alt="doodle-sticker-board" /> | <img src="examples/zh/dark-brush-impact.jpg" width="160" alt="dark-brush-impact" /> |
| 复古纸张拼贴风<br />`retro-kraft-collage` | 高饱和波普爆炸风<br />`pop-burst-commercial` | 丝网版画剪影隐喻风<br />`screenprint-silhouette` | 手绘涂鸦贴纸风<br />`doodle-sticker-board` | 暗调笔刷冲击风<br />`dark-brush-impact` |

</details>

## 节日海报风格（44 种）

从圣诞市集、跨年音乐会到春节家宴和情人节放映会，告诉 Agent 你在筹备什么活动，就能获得对应的节日风格推荐。点击拼图可放大查看每款海报和风格 ID。[查看精选海报](examples/festival-sampler.jpg)

|  |  |
|:--:|:--:|
| <a href="examples/festivals/christmas.jpg"><img src="examples/festivals/christmas.jpg" width="222" alt="圣诞海报的 10 种风格" /></a><br />**圣诞** · 10 种 | <a href="examples/festivals/new-year.jpg"><img src="examples/festivals/new-year.jpg" width="222" alt="元旦与跨年海报的 10 种风格" /></a><br />**元旦与跨年** · 10 种 |
| <a href="examples/festivals/spring-festival.jpg"><img src="examples/festivals/spring-festival.jpg" width="310" alt="春节海报的 14 种风格" /></a><br />**春节** · 14 种 | <a href="examples/festivals/valentine.jpg"><img src="examples/festivals/valentine.jpg" width="222" alt="情人节海报的 10 种风格" /></a><br />**情人节** · 10 种 |

### 迎新年份与春节生肖

没指定年份时，Skill 会根据当地日期选择要迎接的年份和对应的春节生肖。做跨年倒计时海报时，活动日期可以写 12 月 31 日，主标题则迎接下一年。做春节贺图时，可以指定生肖，也可以让画面保留生肖，文字只印祝福语。

下面四张贺图的需求里都没写年份和生肖，Skill 自动选用了 **2027 羊年**。剪纸适合民俗贺卡，灯彩适合元宵灯会，泥塑适合亲子拜年，金箔适合品牌贺岁。

![MiniMax H3 Image 生成的四张 2027 羊年海报，依次为剪纸、灯彩、泥塑和金箔](examples/festivals/spring-zodiac.jpg)

[一剪迎春](examples/festivals/zodiac/zh/cny-zodiac-cutpaper.jpg) · [生肖灯彩](examples/festivals/zodiac/zh/cny-zodiac-lantern.jpg) · [泥塑报喜](examples/festivals/zodiac/zh/cny-zodiac-clay.jpg) · [金箔藏形](examples/festivals/zodiac/zh/cny-zodiac-foil.jpg) · [对比英文样张](examples/festivals/spring-zodiac-en.jpg)

## 参考图、品牌 Logo 和二维码

附上素材，说明你希望保留什么、放在哪里。例如「用这张咖啡罐实拍图做新品海报，把预约品鉴的二维码放在右下角」。前两组示例中的二维码均指向 [SummaGraph](https://www.summagraph.com/)，可打开大图扫码体验。

| 场景与输入素材 | 中文 · H3 Image | 英文 · GPT-Image |
|---|:-:|:-:|
| **咖啡新品 · 商品照与二维码**<br /><br /><img src="examples/ref-cases/assets/coffee_tin.jpg" width="110" alt="商品图" /> <img src="examples/ref-cases/assets/qr-summagraph.png" width="110" alt="summagraph.com 二维码" /> | <img src="examples/ref-cases/case1-product-qr-zh.jpg" width="200" alt="商品图+二维码 中文" /> | <img src="examples/ref-cases/case1-product-qr-en.jpg" width="200" alt="商品图+二维码 英文" /> |
| **设计展览 · Logo 与二维码**<br /><br /><img src="examples/ref-cases/assets/logo_atelier_dark.png" width="140" alt="品牌 Logo" /><br /><img src="examples/ref-cases/assets/qr-summagraph.png" width="110" alt="summagraph.com 二维码" /> | <img src="examples/ref-cases/case2-logo-qr-pure-zh.jpg" width="200" alt="Logo+二维码 中文" /> | <img src="examples/ref-cases/case2-logo-qr-pure-en.jpg" width="200" alt="Logo+二维码 英文" /> |
| **建筑讲座 · 讲者照与 Logo**<br /><br /><img src="examples/ref-cases/assets/speaker_portrait.jpg" width="110" alt="主讲人肖像" /><br /><img src="examples/ref-cases/assets/logo_atelier_dark.png" width="140" alt="品牌 Logo" /> | <img src="examples/ref-cases/case3-portrait-logo-zh.jpg" width="200" alt="人物肖像+Logo 中文" /> | <img src="examples/ref-cases/case3-portrait-logo-en.jpg" width="200" alt="人物肖像+Logo 英文" /> |

发布前请核对人物相貌、商品标签和海报上的文字，并用最终导出的图片实测扫码。

## 安装和使用

使用支持 Skill 和图片查看的 Agent，并接入生图工具。没有生图工具时，也可以先生成提示词，交给其他工具出图。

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

### 快速上手

安装后，直接把下面的需求发给 Agent。也可以在 Claude Code 中用 `/poster-generator`，在 Codex 中用 `$poster-generator`。

```text
做一张 9:16 的中文新品发布海报，使用 glassmorphism-ui 风格。
顶部「2026 开发者预览版」
主标题「LUMEN 2.0」
副标题「让界面如光般轻盈」
说明「自适应空间毛玻璃引擎 · 毫秒级流体交互」
功能「实时光学折射 / 跨端组件同步 / 零代码动效时间轴」
底部「6月10日全球开放公测 · lumenofficial.dev」
```

[查看这张海报的效果](examples/zh/glassmorphism-ui.jpg) · [查看英文版](examples/en/glassmorphism-ui.jpg)

想让 Agent 帮你选风格，可以把第一句换成「做一张 9:16 的中文新品发布海报，自动选择风格」。

<details>
<summary>更多用法和可选参数</summary>

```text
帮我做一张这个活动的 9:16 竖版中文海报（风格可选，例如 luxury-editorial）
主题：2026 设计系统大会
时间：2026年6月26日–6月28日 · 上海
...
```

| 参数 | 用法 |
|---|---|
| `--style` | 指定通用风格或节日风格的 ID。 |
| `--festival` | 可选 `christmas`、`new-year`、`spring-festival`、`valentine`。 |
| `--aspect` | 默认 `3:4`，也可用 `9:16`、`2:3`、`4:5`、`1:1`、`16:9`。实际输出取生图工具支持的相近尺寸。 |
| `--lang` | 默认跟随输入语言，可指定 `zh`、`en` 等目标语言。 |
| `--backend` | 指定 Agent 已接入的生图工具或模型。示例所用模型均为可选项。 |
| `--ref` | 传入图片路径，也可直接附图。 |

</details>

<details>
<summary>使用参考图、Logo 和二维码的环境要求</summary>

商品、人物、场景或构图参考需要支持图片输入的生图工具。使用原版 Logo 和二维码需要 Python 3.8 或以上版本和 Pillow。可选装 `opencv-python` 自动识别二维码。

```bash
python3 -m pip install "Pillow>=9.1"
```

</details>

## 设计原理与工作流程

![从提取文案、选择风格、设计画面、编写提示词到生图和视觉检查的六步流程](examples/architecture-zh.png)

- **风格与构图**。每种风格保留有辨识度的材质、字形和明暗关系，再为主题设计画面。例如柔光毛玻璃风让信息面板保持正视，把弯曲和折射留给背后的光带。
- **文案与素材**。Agent 区分画面要求和需要印出的原文，为标题、卖点和时间地点分配空间。商品照和人物照用于参考，原版 Logo 和二维码放在预留的位置上。
- **成图检查**。先把同一张海报缩小，检查主体和标题是否醒目，再放大核对文字和素材。缩略图检查不会额外生图。需要重新生成时，默认调整提示词后重试一次。

## SummaGraph 相关工具

[在线海报生成器](https://www.summagraph.com/poster) · [可编辑信息图工作室](https://www.summagraph.com/zh/editable-ai-infographic-generator) · [信息图工具对比](https://www.summagraph.com/best-ai-infographic-generators) · [Agent Skills 与 API](https://www.summagraph.com/zh/agents)

[反馈与风格建议](https://github.com/howardz27/poster-generator-skill/issues) · [MIT 许可证](LICENSE)
