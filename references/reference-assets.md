# Reference Assets Guide (Dual-Pipeline Routing & High-Fidelity Style Transfer)

Read this guide **only when the user provides one or more reference images** (attached in chat or passed via `--ref`). When no user image is supplied, skip this file completely and follow the Pure Text-Only workflow unchanged.

---

## 1. Visual Inspection & Dual-Pipeline Routing

Never guess an image's purpose from its filename alone. **Inspect every user-supplied image visually** (using an image-reading tool), combine what you see with the user's brief, and assign each image to **one role** and **one execution channel**:

| Role | Typical Examples | Channel | Pass to Image-Gen Model? |
|---|---|---|---|
| `product` | Product photo, packaging, food/drink, hardware, book cover, apparel | **Channel A — Generative Img2Img** | **Yes** |
| `portrait` | Speaker/guest headshot, model, performer, mascot/IP character | **Channel A — Generative Img2Img** | **Yes** |
| `scene` | Venue photo, architecture, landscape backdrop | **Channel A — Generative Img2Img** | **Yes** |
| `style_layout` | Reference poster whose visual style, medium, palette, or layout the user wants to follow | **Channel A — Generative Img2Img** | **Yes** |
| `qr_code` | QR code, WeChat mini-program code (小程序码), barcode | **Channel B — Exact-Pixel Overlay** | **NEVER** (models distort modules & break scanning) |
| `strict_logo` | Brand logo / emblem / app icon that must stay 100% pixel-faithful | **Channel B — Exact-Pixel Overlay** | **NEVER** by default (models warp strokes & shrink icons) |

> **Host Routing Override**: If the host runtime explicitly mandates routing logos as Channel A image references (e.g., a host that only composites QR codes), follow the host override for logos: identify the logo by its 1-based Channel A backend index, preserve the complete supplied artwork from outer contour inward (Section 2D), and skip Channel B logo reservation and paste. Keep `qr_code` in Channel B always.

### Mixed Multi-Image Routing & 1-Based Channel A Indexing
A single brief frequently combines both channels (e.g., upload 1 = `event_qr.png`, upload 2 = `coffee_tin.jpg`, upload 3 = `ref_poster.jpg`):
- **Send ONLY Channel A images** (`coffee_tin.jpg`, `ref_poster.jpg`) to the image backend.
- **Re-index strictly 1-based by what the image backend actually receives**: in `prompts/poster.md`, `coffee_tin.jpg` is `参考图1` (`Image 1`) and `ref_poster.jpg` is `参考图2` (`Image 2`). Never refer to an excluded Channel B QR code as `参考图1`!
- Hold **all Channel B images** out of the image backend; reserve clean slots/zones in the prompt, render to `poster_raw.png`, and composite them afterward with `<skill_dir>/scripts/composite_overlay.py`.
- **Exception for `strict_logo`**: If the user explicitly asks to print/emboss their logo *onto a 3D surface inside the scene* (e.g., embossed on a coffee cup or glowing neon sign) rather than placing a flat graphic/mark, route it to Channel A instead.

---

## 2. Channel A: Generative Img2Img & High-Fidelity Style Reference

### 2A. Image Backend Capability Check
- Confirm that the discovered image backend supports reference-image / image-to-image input (e.g., `-i/--image`, `images/edits`, `reference_images`).
- If multiple backends exist, prefer one with strong multi-image / product-fidelity editing support.
- If **no** available backend supports reference-image input, inform the user before rendering instead of silently dropping their image.

### 2B. Style Routing & The 6 Reference Scope Modes

First distinguish genuine **content assets** (`product`, `portrait`, `scene`, `strict_logo`) from **style/layout references** (`style_layout`). A logo, screenshot, or product shot alone is NOT a style reference. A style reference for another product supplies **zero** facts, features, UI screens, dates, brands, or copy for the new poster.

1. **With `product` / `portrait` / `scene` alone (NO `style_layout`)**:
   - Unless the user explicitly requests heavy stylization (e.g., "画成水彩/黏土/版画"), strongly prioritize **photography- & real-object-friendly style cards** so the supplied subject integrates naturally:
     - *Product / Food / Hardware*: `editorial-hero-photo`, `dark-brush-impact`, `quiet-window-luxury`, `liquid-mineral-tech`, `inflatable-transparent-pop`, `glassmorphism-ui`, `kinetic-action-type`
     - *Portrait / Stage / Speaker*: `magazine-type-layer`, `kinetic-action-type`, `cinematic-contrast`, `luxury-editorial`
   - If the supplied image is already an illustration/3D mascot, match compatible illustration/graphic cards (`doodle-sticker-board`, `pop-burst-commercial`, `tactile-clay-diorama`, `gouache-storybook`, `risograph-zine`, `retro-kraft-collage`).

2. **With one or more `style_layout` images**:
   - **Style Lock Rule**: When `--style` is omitted, `auto`, or `reference-style`, lock **`reference-style`** immediately (even in mixed multi-image sets or layout-only briefs) and **DO NOT open `references/style-index.md` or any `references/styles/*.md` card**. Opening a catalog card contaminates the prompt with foreign colors, motifs, and fonts. Only read a catalog card if the user explicitly specified `--style <catalog-id>`.
   - **Default Scope & Palette Lock Rule**: If the user uploads a reference poster without explicitly narrowing it (e.g., `"参考这张图做海报"` / `"做成这个风格"`), default to **Scope A (Full Style + Layout)** and **strictly preserve the reference image's exact color palette & proportions** (ground, primary, secondary, and small vivid accents — directly from `analyze_reference.py`). **Never swap the reference's palette for a "topic-matching palette" unless the user explicitly requests a new color scheme or brand palette** (even in Scope C Layout-Only, keep the reference's color mood unless the user specifies replacement colors!).
   - Immediately classify the user's request into **one of the 6 Reference Scope Modes** and enforce its strict boundary:

| Scope Mode | Typical User Intent | **LOCK from Reference** | **REPLACE / ADAPT** | **DROP COMPLETELY** |
|---|---|---|---|---|
| **A. Full Style + Layout** | "做成这个风格 / same visual style / 沿用风格和留白" | Medium, surface craft/grain/flaws, exact color architecture & ratios, lighting/shadow, typography anatomy (axis, direction/tilt/columns, letterform, line rhythm, ink wear), composition skeleton, bleed/open-space map, signature visual device | Focal subject (re-illustrated/shot in the **exact same medium & geometry**), verbatim copy | ALL old text, logos, dates, badges, watermarks; unsupported text slots; seals/stamps if forbidden |
| **B. Style Only (Cross-Aspect / Free Layout)** | "沿用这种画风但做16:9横版 / 保持风格重新排版" | Medium, tactile craft/grain/border, exact color roles & ratios, lighting/contrast, typography vibe & treatment, visual motif grammar | Composition skeleton adapted naturally to target `--aspect` & copy density; new subject & copy | Old vertical/horizontal squishing; old copy/marks/props |
| **C. Layout / Hierarchy Only** | "只借版式 / strictly as a visual layout reference" | Reading order, alignment axis (left / center / right), headline span/height/condensed-vs-wide proportion, subtitle scale & gap, hero visual weight & edge reach, open-space location | Requested brand palette, medium/flatness, subject/brand artwork, verbatim copy (preserving exact case!) | Reference's colors, textures, decorative shapes, phones/props/bubbles/URLs — **do not even mention them in negation** |
| **D. Multi-Ref Split Role** | "图1给版式，图2给配色质感" / "图1商品，图2版式" / "图1人像，图2杂志风" | Bind EACH Channel A image strictly to its assigned dimension (`参考图1` → X, `参考图2` → Y) | Each dimension draws ONLY from its bound image — zero cross-bleed | Everything outside each image's assigned role |
| **E. Palette Only** | "只取参考图配色，不借图案字体版式材质" | Exact dominant + secondary + small vivid accent colors & their visual balance | Medium, flatness/texture, layout, typography, aspect, subject | Reference's motifs, textures, halftone dots, typography, layout |
| **F. Catalog Style + Local Ref Cue** | Explicit `--style <catalog-id>` + ref for position/mood | Catalog card's Locked Genes (medium, texture, palette rule, font skeleton) + ONLY the requested ref cue (e.g., headline corner) | Subject & copy | Reference's medium, paper/texture, palette, props |

---

### 2C. Mandatory Reference Visual DNA Extraction (Why Style Transfer Works or Fails)

**Root Cause of Style Drift**: Passing a reference image with a vague prompt ("沿用参考图1的视觉质感、构图张力与色彩氛围") fails because modern image models are **text-steered**—every visual dimension you leave vague or contradict reverts to generic AI defaults. To make the output unmistakably look like the original style, **dissect the reference image into a concrete Visual DNA spec FIRST**, so both the text prompt and the reference pixels pull in the exact same direction.

#### Step 1 — Objective Visual Grounding (When Python Is Available)
Before drafting `prompts/poster.md`, run the zero-dependency analyzer on each `style_layout` image:
```bash
python3 <skill_dir>/scripts/analyze_reference.py <ref_image> --grid poster/{topic-slug}/ref1_grid.png
```
Inspect **BOTH**:
1. The **JSON output**: exact dimensions/aspect, ground hex & luminance, `has_thin_border`, `texture_level`, exact top 4–6 **palette hexes + area %** (including small vivid accents like bright yellow or orange that are easily overlooked!), `top_third` / `lower_two_thirds` alignment balance (`left-weighted` / `centered` / `right-weighted`), `edge_bleeds`, and `open_space_zones`.
2. The **`ref1_grid.png` coordinate grid** (using your image-reading tool): visually confirm exact left/center/right alignment against the cyan `50%` centerline, exact title vertical/horizontal/tilted orientation and column/line count, exact hero boundaries and bottom reach, and exact negative-space regions.

*(If Python is unavailable, inspect the reference image carefully at both thumbnail and full scale to read the same 6 DNA dimensions below.)*

#### Step 2 — Dissect All 6 Visual DNA Dimensions (Within Requested Scope)
Keep this breakdown internal (never paste analysis headers into `prompts/poster.md`), and translate every locked observation directly into positive visual directions in `prompts/poster.md`:

1. **Medium, Surface Craft & Lighting (媒介、工艺与光影)**:
   - Identify the **exact rendering medium**—never settle for generic "插画/设计感": e.g., 4-color flat vintage screenprint (`四色平涂丝网版画`), Risograph coarse halftone dot overprint with slight ink misregistration (`孔版粗网点叠印与轻微错版`), wet-on-dry ink wash on warm fibrous xuan paper (`微纹暖米宣纸淡墨晕染`), hard side-lit gritty studio photography + dry-brush streak (`深炭灰颗粒底硬侧光摄影+粗犷干笔刷痕`), radial-halftone pop comic with thick black ink outlines & hard offset shadows (`波普放射网点漫画粗黑描边硬投影`), matte handmade polymer clay pop-up diorama (`圆润哑光手作黏土立体书微缩摄影`), or pure flat zero-texture digital graphic (`纯净平整实色平面，无纹理无渐变`).
   - Record **surface details**: paper fibers, ragged/worn cream outer border (`四周留一线不规则做旧米白纸边`), halftone dot coarseness, directional window shadow angle, or crisp matte edge cleanliness.
2. **Color Architecture & Area Ratios (色彩结构与面积配比 — 默认严格保留原图配色)**:
   - **Color is the #1 instant recognition cue of a visual style.** Unless the user explicitly specifies a replacement/brand palette, **strictly lock the reference image's exact colors and approximate area ratios** from `analyze_reference.py` + visual inspection — do **NOT** re-color the poster to match the new topic (e.g., do not swap a dark charcoal + neon lime reference to coffee brown just because the new topic is espresso, unless the user explicitly asks to change colors):
     - Ground color (~50–85% or full-bleed dark/light base)
     - Dominant subject/mass color
     - Secondary graphic/text color
     - **Tiny vivid accent color** (e.g., ~1–4% orange switch light, bright yellow detail, neon green brush swipe) — **never drop an authentic small accent in Full Style, Style-Only, or Palette-Only mode, and never invent a foreign color (like gold) not present in the reference!**
3. **Typography Anatomy & Geometry (字体骨架与精确排布)**:
   - **Alignment axis**: Is the title strictly **left-aligned**, **centered on the 50% midline**, or **right-aligned**? Do headline and subtitle share that exact axis? **Never silently flip centered → left-aligned or right-aligned → left-aligned!**
   - **Orientation, columns & angle**: Horizontal vs **1-column vertical** vs **2-column right-to-left vertical** vs **tilted upward ~12°** vs **forward-slanted italic**. Count the EXACT column/line structure on the gridded image!
   - **Letterform anatomy**: Tall ultra-condensed sans (`高挑极窄无衬线`), heavy distressed condensed slab (`极粗压缩磨损板状衬线`), high-contrast editorial serif (`纤细高对比现代衬线`), chunky comic lettering with thick black hard offset shadow (`粗胖倾斜白色漫画字配粗黑描边与硬偏移黑影`), sculpted 3D matte clay lettering (`圆润哑光立体黏土塑形大字`), bold dry-brush calligraphy (`厚重干笔书法`), or clean geometric sans.
   - **Span, scale, case & line-break punctuation**: Match the title's visual width span, vertical height, and headline-to-subtitle scale/gap, while strictly preserving the user's spelling and case (never force mixed case like `CodeOrbit` or `Tasting Session` into ALL CAPS). **Line-break punctuation**: when a short display headline contains an internal clause comma (`，` / `、` / `,`) and breaks across two lines or two vertical columns (e.g., `一纸一折，飞向春天` → right col `一纸一折`, left col `飞向春天`), **omit that redundant mid-break comma**—the clean line/column break replaces it naturally so no awkward comma dangles below a column (still keep sentence-ending `!`/`?` and subtitle periods like `Keep the passage open.`).
   - **Separated non-adjacent display zones & shorter replacement numerals**: When a reference splits its giant display headline across two separate regions divided by a central graphic (e.g., top giant word above a cutout + bottom giant words below it), assign each zone its own explicit verbatim word group in Part 3 (`顶部巨字：“OPEN”` + `下半幅两行巨字：“SOURCE LAB”`) so neither giant text zone is left unassigned for the model to backfill with reference text! Likewise, when a **shorter price or numeral** replaces a giant longer numeral in the reference (e.g., 2-digit `"¥48"` replacing a 3-digit price in the reference), **never force it to stretch edge-to-edge across the old 3-digit width**—state the exact concise character/digit count with clean breathing margin (`仅两位数字的巨型价格，右端留出干净底色边距，绝不混入参考图原价格的多余数字：“¥48”`) so the model never grafts a leftover digit onto the new price!
   - **Cross-language typography rule**: When transferring a Chinese reference to English (or English to Chinese), preserve the exact visual weight, width, contrast, ink craft, and alignment energy, while using natural reading orientation for the target language (never stack individual English letters vertically!).
4. **Composition Skeleton, Silhouette & Negative-Space Map (构图骨架与留白地形)**:
   - Trace the **entire visual mass** as one silhouette: is the hero **left-anchored with an open right void** (e.g., bottom-left bottle + empty right half), **bottom-right bleeding with an open left void**, **centered with symmetrical margins**, or **full-bleed edge-to-edge**?
   - Note **edge bleeds** (`左/右/底边出血`) vs **clean breathing margins**, **type-subject depth overlap** (e.g., giant magazine masthead tucked slightly behind the subject's hair/head; foreground brush streak slashing across lower third), and **exact locations of intentional open space** described as continuous surface material (never raw blank boxes).
5. **Signature Visual Device (标志性视觉装置)**:
   - Every strong reference poster has 1 defining graphic trick (e.g., a giant silhouette whose interior opens into a diagonal negative-space light beam carrying tiny silhouettes; an open upright pop-up book sitting on a bevelled plinth; skewed white comic callout panels with thick black hard borders + a solid black footer bar; an overhanging snowy ink-wash roof eave framing a small quiet object at bottom-left; a low-angle curved retro-futurist dome under a streaking orbital arc).
   - **In Full Style / Style-Only mode, recreate that EXACT visual device for the new topic!**
   - **In Object-Swap Full-Style mode** (e.g., swapping a kettle for a celadon teacup under ink-wash eaves), **preserve the surrounding architectural/environmental framing** (eaves, pillar, stone ledge, distant mist, paper grain) and replace ONLY the focal object!
6. **Logo vs. Main Visual Separation, Content Omission & Scope Hygiene (标志不冒充主视觉、删减与防污染)**:
   - **NEVER turn a `strict_logo` / app icon into a giant blown-up main visual**: A logo is a brand identity mark, not a giant sticker. Never stretch a logo to 60–90% of the canvas width to substitute for a missing hero! Keep brand marks at a disciplined, designer-grade scale:
     - *App-launch layout reference without UI screenshots* (e.g., a reference poster showing a hand holding a smartphone): **preserve the reference's clean physical smartphone / hand-held device silhouette** as the unmistakable app-launch hero reaching the bottom edge, but render its display as a **pure, clean solid-color brand splash screen (纯色极简启动页)** with **ZERO invented UI elements** (no search bar, no status icons, no buttons, no charts, no menus, no fake widgets, no floating feature pills) — seating the authentic official logo neatly centered inside the phone screen at realistic app-icon scale (~20%–28% of poster width)!
     - *Brand logo + style reference with a poster topic*: generate an authentic visual for the brief's topic in the reference's style as the hero visual, and place the logo cleanly at secondary brand-mark scale (~14%–24% width in a quiet corner/header/footer).
     - *Pure typographic brand poster (when devices/illustrations are explicitly excluded)*: let crisp typography, grid structure, and generous intentional negative space carry the composition while keeping the logo at a restrained brand-mark scale (~20%–32% width).
   - **Remove unsupported material + its slots completely**: If the reference had feature pills, search bars, dates, URLs, statistics, or a red seal that are NOT authorized by the brief, delete them AND their layout slots completely.
   - **Zero Negative-Object Enumeration**: Never list excluded reference props/colors in `prompts/poster.md` (e.g., avoid `不借用紫色、气泡、加号、网址`). Naming forbidden objects activates them in image models. State the reference's scope cleanly once in Part 1, then describe ONLY the approved final elements positively.

---

### 2D. Prompt Fidelity Directives (Insert in Part 2 of `prompts/poster.md`)

Always map every Channel A image by its exact 1-based backend input order (`参考图1`, `参考图2`, …):

- **Full Style + Layout (`style_layout`, Scope A)**:
  State in Part 1: `一张【题材】【画幅】海报，严格复刻参考图【编号】的【具体媒介工艺】视觉风格、色彩结构、字体气质与构图骨架，仅将画面主体与文案替换为新内容——`
  Then in Part 2 + Part 3, explicitly spell out EVERY locked visual gene from Section 2C (medium/grain/border, exact color roles & ratios, signature visual device, exact new subject matching original silhouette/bleed, and exact headline/subtitle orientation/alignment/tilt/letterform). Never stop at a vague "参考图1的风格".
- **Style Only / Cross-Aspect (`style_layout`, Scope B)**:
  State in Part 1: `一张【画幅】【题材】海报，严格沿用参考图【编号】的【具体媒介工艺】画风、肌理、色彩配比与字体气质，按【目标画幅】重新组织构图——`
  Lock all medium/color/texture/type-treatment DNA in Part 2, and build a clean target-aspect composition skeleton (e.g., left-right split for 16:9).
- **Layout Only (`style_layout`, Scope C)**:
  State in Part 1: `一张【画幅】【题材】海报，参考图【编号】仅提供空间比例、对齐轴线与信息层级，采用【指定底色与平面/材质处理】，画面仅包含以下获准素材与文案——`
  Describe ONLY the approved background, real subject/artwork geometry (with weight redistribution if needed), and verbatim copy matching the reference's exact alignment axis, span, and condensed/regular letterform proportions.
- **Multi-Ref Split (`style_layout` + `style_layout` / `product` / `portrait`, Scope D)**:
  Explicitly bind each image by its 1-based Channel A index in Part 1: e.g., `参考图1仅提供版式骨架、文字方向与留白重心，参考图2仅提供配色结构与印刷网点质感` or `参考图1为真实主体/人像，严格按参考图2的【具体风格】与前后景穿插版式制作`.
- **Palette Only (`style_layout`, Scope E)**:
  State in Part 1: `一张【画幅】【题材】海报，参考图【编号】仅提供核心配色组合（含主底色、主色、辅色与小面积点缀色），版式、图形、字体与平整无纹理材质全部重新设计——`
- **Product (`product`)**:
  > `严格以参考图【编号】中的真实商品为主体，完整保留其外观轮廓、结构比例、核心配色、表面材质与包装上原有的标志/文字，不篡改、不替换商品形态；按本海报的构图位置、布光方向与景深自然融入画面。`
- **Portrait / Mascot (`portrait`)**:
  > `严格保留参考图【编号】中人物的五官特征、神态、眼镜/发型与造型辨识度（或 IP 形象的比例与配色），按参考图【版式编号】的镜头裁切、色调氛围与字图前后景穿插关系自然融入画面。`
- **Scene (`scene`)**:
  > `以参考图【编号】中的实景空间/建筑为环境基底，保留核心地标结构与透视关系，按本海报的色调与光线氛围统一调色并留出清晰的文字层级空间。`
- **Complete Brand Artwork / Logo Routed to Channel A (Host Override or 3D Surface)**:
  Inspect from outer contour inward (note opaque backing shape, rounded corners, faint border, inner symbol strokes, and internal spacing). **Keep the logo at a refined, authentic brand-mark scale — never blow it up into a giant 60–90% sticker!**
  - *Inside a clean app-launch smartphone splash screen (when no UI screenshot was supplied)*: keep the phone screen a pure solid dark/brand color with **zero UI widgets/search bars/buttons**, and seat `参考图【编号】` centered neatly inside the screen at authentic app-icon scale (~20%–28% of poster width):
    > `将参考图【编号】作为完整品牌标志原样置入手机纯色极简启动屏正中一次，保持精炼克制的真实应用图标比例（宽约占整个画幅的 22%–26%，绝不巨幅撑满整张海报）：从最外沿向内完整等比保留原有【外轮廓、底色与转角】及内部【符号形态、色值、笔画与间距】，不重绘、不裁切、不拉伸、不加发光或阴影；手机屏幕内除这枚原版标志外完全纯净平整，不添加任何搜索栏、图标、按钮、图表或虚拟界面元素。`
  - *As a corner / header / footer brand signature*: keep it secondary (~14%–24% width) in a clean high-contrast zone with clear breathing space.

---

## 3. Channel B: Slot Reservation & Precision Compositing (`qr_code` & `strict_logo`)

### 3A. Prompt-Time Slot Reservation (Zero Ugly Blank Boxes)
Respect `references/prompt-recipe.md`'s Anti-Failure Rules—never write raw percentage blank boxes like `"右下角留 20% 空白"`. Instead, integrate the reserved slot as a **style-native physical carrier or clean typographic zone**:

1. **Reserving Clean Space for `qr_code` (NO AI-Drawn White Box!)**:
   - Choose a balanced low-conflict position (default: **bottom-right**; or **bottom-center** / **bottom-left** inside a clean footer band to match the composition skeleton).
   - **NEVER ask the image model to draw a white placeholder box / white card in `poster_raw.png`!** When the AI paints a white box AND the compositor pastes a white-quiet-zone QR card inside it, you get ugly double white frames, mismatched sizes, and a baked-in box you cannot reposition.
   - Instead, reserve **clean unobstructed breathing space** in `poster_raw.png` using natural continuous poster background (keeping subjects, props, and text cleanly clear of that corner), and let `composite_overlay.py` add the QR code's **own single crisp, tight `#FFFFFF` quiet zone** at exact compact scale:
     > `主体与全部文案自然避开画面【目标角落，如右下角】，该角落保持画面原有自然背景材质与光影连续干净，不放置杂物、装饰或文字，也绝不绘制白色占位框、白色卡片或假二维码，留作后期直接精准叠加二维码的安静区域。`
   - **Strict Compact Utility Scale**: A QR code is a **secondary functional corner badge**, NOT a co-hero competing with the product! Composite it at **~15%–18% of poster width** on portrait posters (visibly smaller than the main product/subject, NEVER 28%–40% wide!).
   - If the user provided a scan prompt (e.g., `扫码报名` / `Scan to RSVP`), place it cleanly **to the left of or immediately beneath** the quiet QR corner—never overlapping the QR area. Do **not** invent a scan caption if the user didn't provide one.

2. **Reserving Space for `strict_logo` (Default Channel B Path)**:
   - **Corner / Header / Footer Signature Logo** (default for most posters): Choose an uncluttered header or footer corner (e.g., **top-left**, **top-right**, or **bottom-center**, ~14%–26% width, away from any QR slot) with strong luminance contrast against the logo's actual color.
   - **App-Launch Brand-Splash Phone Screen** (for app-launch layout references like a hand holding a smartphone when no UI screenshot was supplied): Render the clean, sleek hand-held smartphone frame as the main visual reaching the bottom edge, and keep the entire interior of the phone screen a **pure, uninterrupted solid dark/navy color** with clear luminance separation from the logo's outer edge (e.g., solid deep navy `#0D1B35` screen around a pure-black rounded-square app icon), **ZERO UI chrome, ZERO search bar, ZERO AI-drawn icon inside the screen** (`手机屏幕内部为完全纯净连续的纯深藏蓝纯色启动屏，不画任何搜索栏、按钮、界面元素或标志，留作后期居中置入官方原版标志的区域`). Then visually locate the phone screen center on `poster_grid.png` and composite the exact-pixel logo cleanly centered inside the screen at realistic app-icon scale (~22%–28% of poster width, e.g., `--type logo --region 0.36,0.52,0.64,0.72 --anchor center`)!
   - **Mandatory Anti-Duplicate Command**:
     > `预留的品牌标志置入区保持干净简洁、无杂乱线条或主标题遮挡；模型绝不要自行绘制、拼写或编造任何品牌 Logo 或徽标图形。`

3. **Conditional Guardrail Footer (Replaces Part 4 in `prompts/poster.md` ONLY when Channel B is active)**:
   - **When `qr_code` is present** (no Channel B `strict_logo`):
     ```text
     画面文字仅使用双引号内的文案，逐字准确、清晰无乱码、每项只出现一次，不画引号，不把设计描述写成文字，不自行补写日期、年份、星期、时刻或落款；目标角落保持画面自然背景干净连续，绝不绘制白色占位框、白色卡片或任何假二维码、点阵和纹路；不添加水印、伪造标志或额外按钮。
     ```
   - **When Channel B `strict_logo` is present** (no `qr_code`):
     ```text
     画面文字仅使用双引号内的文案，逐字准确、清晰无乱码、每项只出现一次，不画引号，不把设计描述写成文字，不自行补写日期、年份、星期、时刻或落款；模型不自行绘制或编造任何品牌 Logo 或徽标，不添加二维码、水印或额外按钮。
     ```
   - **When both `qr_code` and Channel B `strict_logo` are present**:
     ```text
     画面文字仅使用双引号内的文案，逐字准确、清晰无乱码、每项只出现一次，不画引号，不把设计描述写成文字，不自行补写日期、年份、星期、时刻或落款；目标角落保持画面自然背景干净连续，绝不绘制白色占位框、白色卡片或任何假二维码和点阵；模型也不自行绘制或编造任何品牌 Logo 或徽标，不添加水印或额外按钮。
     ```
   *(For English-only posters with Channel B assets, add `画面中所有可见文字必须严格使用双引号内的英文原文，绝不出现任何汉字或中文字符` at the start of the footer.)*

### 3B. Render Base Image to `poster_raw.png`
When **any Channel B asset** is active, save the image backend's output to:
`poster/{topic-slug}/poster_raw.png`
(Keep `poster_raw.png` untouched so you can re-composite or adjust placement instantaneously without re-calling the image backend.)

### 3C. Inspect & Composite Using `<skill_dir>/scripts/composite_overlay.py`
The built-in compositor script lives at `<skill_dir>/scripts/composite_overlay.py` (relative to `SKILL.md`) and requires only Python 3 + Pillow.

**Step 1 — Inspect `poster_raw.png`, auto-score unobstructed QR slots, and render the coordinate grid:**
```bash
python3 <skill_dir>/scripts/composite_overlay.py inspect \
  poster/{topic-slug}/poster_raw.png \
  --anchor bottom-right \
  --size-ratio 0.165 \
  --grid poster/{topic-slug}/poster_grid.png
```
This prints JSON with:
- `suggested_qr_slots` (automatically scored low-occlusion, non-overlapping positions near `--anchor`, avoiding subjects/text/sharp edges, drawn in **emerald green `S#1`, `S#2`, …** on `poster_grid.png`),
- `candidates` (legacy reserved box detector, if any),
and saves a `0.1`-step coordinate grid preview to `poster_grid.png`.

**Step 2 — Visually read `poster_grid.png` to confirm exact placement & alignment:**
- Open `poster_grid.png` with your image-reading tool.
- For **`qr_code`** (3-layer placement control without any AI white box):
  1. Check the green auto-suggested slot `S#1` (`suggested_qr_slots[0]["region_norm"]`) — verify it touches zero subjects, props, or text and sits comfortably inside the poster's safe margins.
  2. Check visual alignment against the poster's layout grid (e.g., align the QR's bottom edge cleanly with the product base or bottom safe margin, or right-align cleanly with text/margins). If `S#1` is great, pass its exact `region_norm`; if you want tighter visual alignment, nudge `--region x1,y1,x2,y2` directly from the `0.0–1.0` grid lines (~15%–18% wide).
  3. By default (`--card-bg #FFFFFF`, `--quiet-zone 0.07`, `--no-shadow`, `--auto-snap` off), `composite_overlay.py` gives the QR code **its own single crisp, tight white quiet zone** for universal scan reliability—with **zero extra AI-drawn outer white frame** and zero drop-shadow clutter. (Pass `--card-bg transparent` or `--card-bg auto` only if the user explicitly asks for a borderless transparent QR.)
- For **`strict_logo`**:
  - Read the exact clean corner, header, or phone-screen interior bounds from `poster_grid.png` and pass `--region x1,y1,x2,y2 --anchor top-left` (or `center` when centering an app icon inside a solid phone splash screen at refined brand-mark scale ~20%–28% of poster width).

**Step 3 — Paste Channel B asset(s) onto `poster_raw.png` → `poster.png`:**
- **Single QR code** (single crisp white quiet zone, compact ~15%–18% width — never a double white box or giant sticker!):
  ```bash
  python3 <skill_dir>/scripts/composite_overlay.py paste \
    --poster poster/{topic-slug}/poster_raw.png \
    --overlay /abs/path/to/qr.png \
    --out poster/{topic-slug}/poster.png \
    --type qr \
    --region 0.78,0.84,0.95,0.94
  ```
  *(Check `"qr_verify"` (`"scannable": true`) and `"qr_width_ratio"` in JSON stdout. If `"oversized_qr_warning": true`, shrink `--region` to ~15%–18% wide. Because `poster_raw.png` has no baked-in AI white box, you can fine-tune QR coordinates/size instantaneously by re-running `paste` on `poster_raw.png` without regenerating!)*
- **Single strict Logo**:
  ```bash
  python3 <skill_dir>/scripts/composite_overlay.py paste \
    --poster poster/{topic-slug}/poster_raw.png \
    --overlay /abs/path/to/logo.png \
    --out poster/{topic-slug}/poster.png \
    --type logo \
    --region 0.05,0.03,0.34,0.09 \
    --anchor top-left
  ```
  *(When centering an app icon inside a clean solid smartphone splash screen, read the screen bounds from `poster_grid.png` and use a refined app-icon region such as `--region 0.36,0.52,0.64,0.72 --anchor center` — never blow a logo up to 70–90% of poster width! Pass `--remove-bg` ONLY if the user gave an opaque box logo that should become transparent; NEVER pass `--remove-bg` when the logo's dark/colored rounded square IS part of the official artwork!)*
- **Both Logo + QR code** (chain two calls):
  1. `poster_raw.png` + `logo.png` → `poster/{topic-slug}/poster_step1.png`
  2. `poster_step1.png` + `qr.png` → `poster/{topic-slug}/poster.png`

**Step 4 — Check Script Verification Output:**
- For QR codes, check `"qr_verify"` in the JSON stdout (`"scannable": true` confirms OpenCV decoded the QR code directly from the final composited `poster.png`).

---

## 4. Mandatory Side-by-Side Reference Visual QA (Step 6)

When inspecting the final `poster.png`, place it mentally **side-by-side against EVERY reference image** and verify all 5 criteria:

1. **Style / Medium Twin Test** *(Scopes A, B, D, E)*: Squint at the reference and `poster.png` side by side. Do they look like sister posters made by the **same designer with the same medium, surface grain/border, lighting, color proportions (including small accents), and visual device**? Reject generic smooth AI rewrites or unrequested catalog-style motifs.
2. **Layout, Alignment & Scale Fidelity** *(Scopes A, C, D, F)*: Verify headline alignment axis (left vs centered vs right), reading direction/columns/tilt angle, headline width/height proportion, hero horizontal balance (left-weighted vs centered vs right-bleeding), and vertical reach / bottom margin. Reject centered drift on asymmetric references, left-aligned drift on centered references, or **an oversized logo stretched across 60%+ of the poster pretending to be the main visual**.
3. **Scope Hygiene & Zero Leakage**: Confirm zero leftover reference copy, zero leaked old logos/badges/URLs/phones, zero unwanted red stamps when marks were forbidden, and zero leaked textures/colors in Layout-Only or Palette-Only modes.
4. **Verbatim Copy, Numerals & Punctuation**: Inspect **every single Chinese/English character, price digit, letter case, and punctuation mark** against `source-{slug}.md` (especially giant price digits replacing a longer reference number, and small-print Chinese characters in dense info cards!). Reject ghosted reference digits (e.g., `¥948` instead of `¥48`), single-character glyph swaps (e.g., `现将` instead of `现场`), dropped/dangling commas, duplicated characters, or invented slogans.
5. **Asset / Channel B Integrity**:
   - Channel A `product` / `portrait` / brand artwork preserves silhouette, proportions, key colors, backing shape, packaging text, and facial identity faithfully.
   - Channel B QR code / strict logo is crisp, unstretched, high-contrast, properly seated at **refined secondary scale** (QR ~15%–18% width with its own single tight white quiet zone—never a double white box from an AI-drawn placeholder and never competing with the hero product; logo ~14%–28% width, never giant-sticker scale), cleanly aligned with zero occlusion of subjects/text and zero AI fake-QR or duplicate-logo residue.
6. **Fast Iteration Rule**: If `poster_raw.png` is strong and only Channel B placement/scale/backing needs adjustment, **re-run `composite_overlay.py` directly on `poster_raw.png`**. If a Channel A render has a single local sizing/cleanup flaw (e.g., subject slightly too wide, tiny unwanted red dot), either apply 1 targeted image edit on `poster.png` or fix the exact line in `prompts/poster.md` and regenerate once.
