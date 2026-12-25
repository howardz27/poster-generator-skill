# Prompt Recipe (Reference-Style & Pure Text-Only)

This prompt structure is model-agnostic and empirically verified across modern native-typography image backends (e.g., GPT-Image, MiniMax H3, Seedream) for high aesthetic craft, faithful style transfer, and near-100% Chinese/English text accuracy.

---

## Reference-Style Prompt Blueprint (When `style_layout` Is Active)

When one or more `style_layout` reference images are active (and `--style` is `reference-style`, or a catalog style combined with a reference cue), **use this Mirror-and-Replace 4-Part Structure** instead of the General Mode template below. Write in concise, concrete **Chinese** for all visual craft, palette, lighting, and spatial instructions, while locking all visible poster copy strictly inside `“双引号”` in the requested `--lang` language.

> **Core Principle — Make Text and Reference Pixels Pull Together**: Never write a vague one-liner like `"沿用参考图1的风格"` and hope the image model guesses the rest. Mirror every locked observation from your `analyze_reference.py` + visual DNA extraction concretely in positive visual prose so the text encoder and image reference reinforce each other 100%.

### Pattern A: Full Style / Style-Only / Multi-Ref Split (Scopes A, B, D, E)
1. **Part 1 — Role & Scope Lock (1–2 sentences)**:
   Name the target aspect ratio, topic, exact 1-based **Channel A** image indices (`参考图1`, `参考图2`, … — skipping excluded Channel B QR/logo overlays!), and the **exact scope** of each image:
   - *Full Style + Layout*: `一张【画幅】【题材】海报，严格复刻参考图1的【具体媒介工艺，如复古四色平涂丝网版画/高饱和波普漫画/手作哑光黏土立体书】视觉风格、色彩结构、字体气质与构图骨架，仅将画面主体与文案替换为新内容。`
   - *Style Only (Cross-Aspect)*: `一张【画幅】【题材】海报，严格沿用参考图1的【具体媒介工艺】画风、肌理、色彩配比与字体气质，按【画幅】重新组织构图，完全替换主体与文案。`
   - *Multi-Ref Split*: `一张【画幅】【题材】海报，参考图1仅提供版式骨架、文字方向与留白重心，参考图2仅提供色彩配比与印刷肌理，仅呈现以下新主体与文案。`
   - *Palette Only*: `一张【画幅】【题材】海报，参考图1仅提供核心配色组合，图形、版式、字体与纯净平整无纹理的平面材质全部重新设计。`
2. **Part 2 — Concrete Visual DNA & New Hero Scene (1–2 cohesive paragraphs)**:
   Concretely articulate every locked visual gene observed from the reference (within scope) applied directly to the **new subject**:
   - **媒介与表面工艺**: Exact medium, grain/paper fiber/halftone dots/ink misregistration/worn outer paper border/hard offset shadow/matte clay texture/studio lighting direction (or flat zero-texture cleanliness for flat/palette-only briefs).
   - **色彩结构与配比（默认严格复刻参考图配色）**: Explicitly lock the reference's exact ground color, dominant mass color, secondary color, and **small vivid accent color** with their hex/hue cues and area proportions (never swap to a topic-guessed palette unless the user explicitly overrides colors; never drop a real accent or invent an ungrounded hue).
   - **构图骨架、核心装置与新主体**: Describe the new subject performing the reference's **exact signature visual device** in the **exact same spatial balance** (left-anchored vs centered vs right-bleeding, bleed edges vs margins, depth overlap with type, and concrete continuous negative-space surfaces). For an object-swap scene (e.g., swapping kettle → celadon teacup under ink-wash eaves), explicitly retain the surrounding framing elements (eaves, pillar, stone ledge, mist, paper grain) while replacing only the focal object.
   - *(If a Channel A `product` / `portrait` is included, weave in its fidelity directive from `references/reference-assets.md` Section 2D.)*
   - *(If a Channel B QR code or logo is active, keep its target corner/zone clean and continuous with the poster's natural surface per `references/reference-assets.md` Section 3A—never ask the image model to paint a white placeholder box for a QR code!)*
3. **Part 3 — Verbatim Copy Map Mirroring Reference Typography DNA (One line per text group)**:
   List each approved text group **once** inside `“双引号”` with **exact position + alignment axis + orientation/tilt/columns + exact letterform anatomy + color/ink treatment + relative scale**:
   - Preserve exact spelling and capitalization. **Line-break punctuation**: when a short display headline has an internal clause comma (`，` / `、` / `,`) and breaks across two lines or two vertical columns, **omit that mid-break comma** cleanly (`右上角自右向左两列竖排，右列“一纸一折”、左列“飞向春天”` — no dangling comma hanging off a column end!). Keep sentence-ending `!`/`?` and full-sentence subtitle periods (e.g., `Keep the passage open.`).
   - **Separated display zones & shorter numerals**: if the reference splits its giant headline across two non-adjacent regions divided by a central graphic (e.g., top giant word + central cutout + bottom giant words), map each zone explicitly to its corresponding verbatim words (`顶部巨字：“OPEN”` + `下半幅两行巨字：“SOURCE LAB”`) rather than putting all words into one quote and leaving the second giant zone unassigned! When a shorter numeral/price replaces a giant longer numeral in the reference (e.g., 2-digit `“¥48”` replacing a 3-digit reference price), never stretch it edge-to-edge across the old width—specify its exact concise digit count and clean margin (`仅两位数字、留有干净边距的价格：“¥48”`) so residual reference digits cannot bleed in.
   - Match the reference's real alignment (`居中` / `左对齐` / `右对齐`), real column/line count (`单列竖排` / `双列竖排` / `两行上扬约12度` / `两行紧排满宽`), and real letterform (`高挑极窄无衬线` / `极粗压缩磨损板状衬线` / `白色倾斜粗胖漫画字配粗黑描边硬影` / `立体圆润哑光黏土塑形字`).
   - Omit every reference text slot that has no matching approved copy — do not describe empty text slots.
4. **Part 4 — Strict Guardrail Footer**:
   Use the matching language/Channel-B guardrail footer below.

### Pattern B: Layout-Only & Strict-Copy Compact Blueprint (Scope C — e.g., Brand / Product Redesign)
When the user wants **layout/hierarchy only** (especially with strict zero-invention copy rules and missing screenshots/features), keep the prompt **razor-clean and strictly positive-only**:
1. **画布与边界** (1 sentence): State aspect ratio, topic, which reference supplies layout/hierarchy ONLY, the approved flat/clean background color & finish, and exact count of approved elements. **Do NOT enumerate excluded reference objects** (no `"不借用手机、手持、气泡、加号、网址"` — leave them completely unmentioned!).
2. **主视觉与品牌标志尺度** (1 concise paragraph): Clearly separate the **main visual / physical carrier** from the **brand logo** (never inflate a logo to 60–90% width as a giant sticker!):
   - For a **real product / subject**: describe its exact alignment (`居中` / `左下方偏左，右侧大片留空` / `右下方出血`), edge anchors, and faithful preservation.
   - For an **app-launch layout reference with a logo and no UI screenshots**: retain the reference's sleek hand-held or bottom-anchored minimalist smartphone silhouette as the hero stage, keep the phone screen a **pure solid-color brand splash screen with ZERO fabricated UI chrome** (no search bar, buttons, icons, charts, or feature cards), and seat the official logo centered neatly inside the screen at a refined app-icon scale (~22%–26% of poster width — placed via Channel B exact-pixel `composite_overlay.py` on a clean solid screen by default, or placed once as Channel A if host routing overrides logos).
   - For a **corner/header brand logo** alongside a poster subject: describe the authentic topic hero in full, and reserve a clean, quiet corner/header zone (or seat the logo secondarily at ~14%–24% width).
3. **原文排版** (1 line per approved copy group): Put exact position, shared alignment axis (`顶部居中` / `左上左对齐`), letterform skeleton matching the reference's visual proportion (e.g., tall condensed modern geometric sans matching a tall narrow headline, preserving exact mixed case!), scale, spacing, and exact verbatim quote on the SAME line. Zero text layout instructions outside these lines.
4. **收尾**: Matching strict verbatim guardrail footer (plus Channel B clause if applicable).

### Pattern C: No-Copy / Textless Style Transfer
When the user explicitly forbids all text (`不要任何文字` / `no text`):
- Follow Pattern A for Parts 1–2 (preserving the reference's full medium, framing scenery, composition weight, and intentional open space where text used to sit).
- **Omit Part 3 completely** (zero quoted strings, zero text slots, and if marks/stamps are also forbidden, explicitly omit any red seal or colored square mark).
- **Part 4 — No-Text Guardrail Footer**:
  ```text
  整幅画面不含任何文字、字母、数字、印章、色块标记、落款、二维码、伪造标志或水印，所有留白区域保持纯净连续。
  ```

---

## Standard 4-Part Prompt Blueprint (Pure Text-Only & Catalog Styles)

Assemble `prompts/poster.md` in this exact order using concise, concrete **Chinese** for all visual genes, craft, lighting, and layout instructions (directly reusing the style card's proven Chinese trigger anchors with zero translation loss), while locking all visible poster copy inside `“双引号”` strictly in the target `--lang` language:

### Part 1: Opening Genre + Style Anchor (1 sentence)
Immediately lock the medium before describing any objects:
```text
一张【具体题材】海报，【风格中文名】——
```

### Part 2: Style Genes + Theme Variables Scene Block (1 cohesive paragraph)
**General Mode** — Write concrete positive visual descriptions—**no percentage coordinates, no "keep 40% completely empty blank area"**:
1. **【风格基因】**: State the card's tactile medium, lighting, ink/paper craft, and font skeleton.
2. **【本次主题变量】**: State this poster's specific **theme palette** (explicitly excluding cliché colors if needed), **composition skeleton**, **subject + concrete action verb + bleed/crop** (e.g., `从右下向左上方大角度蹬踏冲入`, `左右下三边出血`), **type-subject interlock** (e.g., `部分水珠飞跃在左侧白色大字笔画前方`), and **purposeful 2nd-layer craft details** (wordless ticks, halftone shadows, creases, steam).
3. **【触发锚词与画幅】**: Weave the card's de-themed trigger anchors naturally into the scene description (positive visual language first; only add concise material guardrails like `无折痕`/`无褶皱` when the card requires them), followed by orientation & aspect (`竖版9:16。` / `竖版3:4。` / `横版16:9。`).

**Festival Mode** — Keep the opening and scene in Chinese even for English copy. Aim for 200–350 Chinese characters of visual direction, including one concrete interaction, the type placement and a local material detail. Skip planning labels, lists of alternatives, references to other posters and repeated anchor blocks. Quote copy only in Part 3, once per item. For New Year or Spring Festival, apply [the timing rules](festivals/timing.md). Name the selected animal only in the scene unless its name is supplied as copy. When permitted, quote the resolved year once in Part 3. If already in the title, quote the complete title once and refer to the year by role elsewhere. Do the same for line breaks. Never quote both the fragments and the full headline.

### Part 3: Verbatim Copy Map (One line per text group)
List each supplied text group inside `“双引号”` with **exact position + typography + color + scale**. This example assumes all three lines were supplied.
只在此处逐组引用上图原文，保留分隔符和大小写，用排版说明表达换行。明确给出文案清单时，清单外的背景信息只用于构图。示例不是本次文案，缺少的字段连同排版位置一起省去。
```text
顶部一整行顶天立地冷银白超粗磨损大字：“午夜噪浪”
中下方电吉他琴身下方超大冷银白磨损大字：“现场 LIVE”
电吉他上方品红刷痕边缘一行紧凑冷银白粗体副标：“把音量拧到十”
```

### Part 4: Strict Verbatim Guardrail Footer (Always include)
```text
画面文字仅使用双引号内的文案，逐字准确、清晰无乱码、每项只出现一次，不画引号，不把设计描述写成文字，不自行补写日期、年份、星期、时刻或落款，不添加二维码、水印、伪造标志或额外按钮。
```

> **User-Supplied Reference Images**: When the user provides product/portrait/style references, a QR code, or a strict brand logo, apply the Reference-Style Blueprint above (for `style_layout`) and the fidelity directives, slot-reservation rules, and conditional guardrail footer from `references/reference-assets.md`. When no user image is provided, use this pure text-only blueprint verbatim.

---

## Proven Trigger Phrases（高频有效锚词库）

### Medium & Texture（媒介与质感）
- **丝网版画**：复古四色平涂丝网版画、细腻旧纸纤维、油墨颗粒、轻微套色错位、绝无平滑数码渐变
- **硬核商业棚拍**：极深暗调硬侧光超近景商业摄影、锐利质感、动态飞溅细节、真实油光与薄蒸汽
- **手绘涂鸦贴纸**：清新纯色纸底、粗黑手写马克笔抖动线条、厚实白色贴纸剪影外边、亮色手绘胶带与撕纸边缘
- **手作黏土**：圆润哑光黏土与厚卡纸微缩立体场景、手工压痕、柔和阴影、玩具般比例、绝无塑料反光
- **水粉绘本**：水粉干刷与蜡笔描边、可见笔触与纸纹、明亮空气感、绝无 3D 塑料感

### Display Typography（字形锚词）
- **冲击磨损字**：超粗压缩艺术大字、笔画方硬有力、带干笔粗糙磨损质感
- **工业怪诞字**：巨幅几何怪诞无衬线黑字、字距极紧、顶天立地撑满全宽、油墨压印颗粒
- **贴纸手写字**：超大粗黑圆润手写体、整组字外围连成一圈厚实白色贴纸白边
- **干笔书法**：粗犷干笔毛笔行草、飞白明显、笔锋枯润变化
- **时尚衬线**：极细高对比现代衬线、粗竖细横反差强烈、疏排大写英文
- **版画粗宋**：厚重米白粗宋体大字、带轻微版画油墨磨损肌理

### Anti-Failure Rules（避坑铁律）
1. **Never write percentage layout boxes for empty space** (`左上 15%-40% 留白不画任何东西`): models obey "blank" over "style" and output sterile stock images. Use relative spatial verbs and continuous surface materials instead (`撑满全宽`、`从左下斜伸出画`、`上半幅与右侧大片露出温暖米白宣纸面`).
2. **Never leave title font unspecified**: always describe the exact display letterform so the model designs the typography instead of stamping plain system sans-serif.
3. **Never write vague style-reference prompts** (`沿用图1的风格` without concretely describing medium, texture, color ratios, typography anatomy, and visual device): image models drift back to generic defaults unless the prompt concretely mirrors the reference's visual DNA.
4. **Keep copy density realistic**: A single line can carry the poster. Group any supplied supporting details by meaning. If the brief has >80 Chinese characters of dense prose, summarize non-verbatim prose (when permitted) or widen negative space cleanly.
5. **Raw Prompt Only in `prompts/poster.md`**: Store **only** the pure 4-part prompt text in `prompts/poster.md`—never prepend `# Poster Prompt`, `**4 Dynamic Variables**`, or Markdown metadata headers that would pollute the image backend when passed via `$(cat prompts/poster.md)`.

---

## 英文 / 拉丁语海报：中文画面引擎 + 西文字体映射规范（When `--lang en`）

制作纯英文（或拉丁字母）海报时，**不要整篇改写成松散英文长段落**——直接沿用上方**完全一致的中文四段式结构**描述媒介、光影、创意装置、构图张力与触发锚词，仅把双引号内的全部可见文案锁死为英文原文（严格保留拼写、大小写与标点）。
- **在 `reference-style` 模式下**：直接沿用参考图观察到的西文字体骨架、宽窄比例、倾斜角度、对齐轴与层级（遵循用户指定的字体范围与原文大小写），直接使用下方英文尾注，跳过下方的通用风格卡字体映射表与篇幅目标。
- **在通用风格卡模式下**（篇幅约 700–1,100 汉字，节日卡按节日规则），严格应用以下**西文字体映射规则**（绝不把汉字专属字体基因生硬照搬给英文）：

### 1. 西文字体与排版自动映射表
- **东方书法 / 毛笔行草类**（如 `ink-wash-editorial`、`narrative-scroll-paint`、`japanese-ma-minimal`）：
  - **严禁画毛笔英文、狂草英文或把单个英文字母竖排成一串**！
  - 统一映射为：**雕塑感高对比现代西文衬线大字（Didone / Bodoni / Trajan 气质，粗竖细横、锐利优雅）**，按 2–3 行居中或偏心优雅横排在开阔留白区，副标与信息配 **宽字距疏排大写小字（wide-tracked small-caps）**。
- **竖排楷书 / 竖排细宋类**（如 `botanical-stamp-pun`、`watercolor-field-notes`、`torn-horizon-travel`）：
  - **严禁将英文字母硬竖排**！改为 **清雅经典西文编辑衬线体（Garamond / Didone 气质）**，以 2–3 行错落横排或安静的留白区块承载，保证西文自然阅读节奏。
- **商业冲击 / 工业粗野 / 动感巨字 / 透明充气类**（如 `dark-brush-impact`、`graphic-brutalism`、`kinetic-action-type`、`inflatable-transparent-pop`）：
  - 显式指定地道西文大字骨架：**超粗压缩无衬线大写（Druk / Helvetica Black / Impact 气质，字距极紧、行距极密 ~0.85）**；
  - **多词英文主标题强制拆成 2–3 行顶天立地撑满全宽**（绝不缩成扁小单行）。
- **切纸翻层 / 镂空字窗类**（如 `cutout-layer-reveal`、`masked-letter-window`）：
  - 锁死 **超厚实满幅几何粗黑英文方块大写（Poster Gothic / Druk Heavy 气质）**，两行紧排占满画幅 50%–70% 纵高，确保字内镂空摄影/壁画窗口宽大震撼。
- **手绘涂鸦 / 波普漫画 / 黏土 / 水粉 / 物面画布类**（如 `doodle-sticker-board`、`pop-burst-commercial`、`tactile-clay-diorama`、`gouache-storybook`、`object-map-route`）：
  - 多词英文主标题拆成 **2–3 行圆润粗胖手写/漫画大写** 贴近上沿撑满宽度，底部信息贴近下沿，9:16 竖版饱满铺满、不留上下大块死空带。
- **科技界面 / 暗调流体 / 复古拼贴 / 高奢杂志 / 电影类**（如 `glassmorphism-ui`、`liquid-mineral-tech`、`retro-kraft-collage`、`luxury-editorial`、`cinematic-contrast`、`envelope-card-suite`）：
  - 对应指定地道西文字体气质：`VisionOS / Inter 极净几何无衬线`、`Clarendon 活字粗衬线 + 打字机等宽体`、`极细高对比 Didone 衬线`、`A24 / Criterion 电影宽字距片名与极小演职表`、`古典 Trajan / Baskerville 居中雕刻衬线`。
- **节日海报模式**（优先于上方通用映射，按原文大小写，英文按词组横排）
  - `xmas-nordic-modern` / `cny-modern-print` / `ny-kinetic-countdown` / `val-risograph-crush` 用紧排几何重黑或压缩海报体，保留卡片指定的套印或穿插。
  - `xmas-snow-town` / `xmas-ceramic-diorama` / `cny-reunion-feast` 用饱满的手写招牌体或圆角粗衬线。
  - `ny-firework-city` / `cny-gilded-cutout` 用宽笔画雕版粗衬线，长词保持完整。
  - `xmas-fair-isle` / `ny-flip-type` / `ny-chrome-orbit` 用方格、等宽翻牌或宽扁几何字，字面跟随媒介。保留字腔、数字和标点。
  - `xmas-alpine-ski` / `xmas-advent-house` / `ny-first-train` / `cny-homebound` / `val-photo-booth` 用紧凑交通招贴体或人文无衬线，原文给出时刻时用等宽数字。
  - `xmas-diner-flash` / `ny-balloon-parade` / `cny-red-packet` / `val-pop-comic` / `val-chocolate-world` 用圆胖广告字或斜体漫画字。仅主标题使用立体或描边效果。
  - `ny-wish-journal` / `val-date-map` 用马克笔手写体，细节用清楚的印刷体。
  - `cny-zodiac-cutpaper` 用有刀刻感的粗衬线，`cny-zodiac-lantern` 用细长人文衬线，`cny-zodiac-clay` 用圆体，`cny-zodiac-foil` 用疏排高对比衬线。
  - 其余节日卡用高对比展示衬线配清晰小字，保留卡片的字图关系，竖排改为错落横排。

### 2. 英文海报专属 Guardrail 尾注（替换 Part 4）
```text
画面中所有可见文字必须严格使用双引号内的英文原文，逐字拼写准确、大小写与标点一致、清晰无乱码、每项只出现一次，不画引号，不把设计描述写成文字，绝不出现任何汉字或中文字符，不自行补写日期、年份、星期、时刻或落款，不添加二维码、水印、伪造标志或额外按钮。
```

> *(Note: Only if the user explicitly targets an English-only image backend that cannot understand Chinese scene prompts, translate the compiled 4-part blueprint into concise visual English keeping the exact same 4-part paragraph structure and Western typography anchors above.)*
