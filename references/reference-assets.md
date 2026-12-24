# Reference Assets Guide (Dual-Pipeline Routing)

Read this guide **only when the user provides one or more reference images** (attached in chat or passed via `--ref`). When no user image is supplied, skip this file completely and follow the Pure Text-Only workflow unchanged.

---

## 1. Visual Inspection & Dual-Pipeline Routing

Never guess an image's purpose from its filename alone. **Inspect every user-supplied image visually** (using an image-reading tool), combine what you see with the user's brief, and assign each image to **one role** and **one execution channel**:

| Role | Typical Examples | Channel | Pass to Image-Gen Model? |
|---|---|---|---|
| `product` | Product photo, packaging, food/drink, hardware, book cover, apparel | **Channel A — Generative Img2Img** | **Yes** |
| `portrait` | Speaker/guest headshot, model, performer, mascot/IP character | **Channel A — Generative Img2Img** | **Yes** |
| `scene` | Venue photo, architecture, landscape backdrop | **Channel A — Generative Img2Img** | **Yes** |
| `style_layout` | Reference poster whose visual style, palette, or layout the user wants to follow | **Channel A — Generative Img2Img** | **Yes** |
| `qr_code` | QR code, WeChat mini-program code (小程序码), barcode | **Channel B — Exact-Pixel Overlay** | **NEVER** (models distort modules & break scanning) |
| `strict_logo` | Brand logo / emblem (transparent PNG or crisp mark) that must stay 100% pixel-faithful | **Channel B — Exact-Pixel Overlay** | **NEVER** (models warp strokes & misspell wordmarks) |

### Mixed Multi-Image Routing
A single brief frequently combines both channels (e.g., `product.png` + `brand_logo.png` + `event_qr.png`):
- Send **only Channel A images** (`product.png`) to the image backend, keeping track of their exact 1-based input order (`参考图1`, `参考图2`, …).
- Hold **all Channel B images** (`brand_logo.png`, `event_qr.png`) out of the image backend; reserve clean slots in the prompt, render to `poster_raw.png`, and composite them afterward with `<skill_dir>/scripts/composite_overlay.py`.
- **Exception for `strict_logo`**: If the user explicitly asks to print/emboss their logo *onto a 3D surface inside the scene* (e.g., embossed on a coffee cup or glowing neon sign) rather than placing a flat poster corner brand mark, route it to Channel A instead.

---

## 2. Channel A: Generative Img2Img Rules

### 2A. Image Backend Capability Check
- Confirm that the discovered image backend supports reference-image / image-to-image input (e.g., `-i/--image`, `images/edits`, `reference_images`).
- If multiple backends exist, prefer one with strong multi-image / product-fidelity editing support.
- If **no** available backend supports reference-image input, inform the user before rendering instead of silently dropping their product/portrait photo.

### 2B. Style Card Selection with Channel A Images
1. **With `product` / `portrait` / `scene`**:
   - Unless the user explicitly requests heavy stylization (e.g., "画成水彩/黏土/版画"), strongly prioritize **photography- & real-object-friendly style cards** so the supplied subject integrates naturally without losing realism:
     - *Product / Food / Hardware*: `editorial-hero-photo`, `dark-brush-impact`, `quiet-window-luxury`, `liquid-mineral-tech`, `inflatable-transparent-pop`, `glassmorphism-ui`, `kinetic-action-type`
     - *Portrait / Stage / Speaker*: `magazine-type-layer`, `kinetic-action-type`, `cinematic-contrast`, `luxury-editorial`
   - If the supplied image is already an illustration/3D mascot, match compatible illustration/graphic cards (`doodle-sticker-board`, `pop-burst-commercial`, `tactile-clay-diorama`, `gouache-storybook`, `risograph-zine`, `retro-kraft-collage`).
2. **With `style_layout`**:
   - **User also specified `--style <id>`**: Borrow only composition rhythm / mood cues from the reference image while keeping the style card's Locked Genes (medium + typography).
   - **User omitted `--style` and asked to follow the reference image's style**: Adopt the reference image's visual grammar directly (skip the 30 style cards), while still locking verbatim copy, dynamic theme variables, and Visual QA.

### 2C. Prompt Fidelity Directives (Insert in Part 2 of `prompts/poster.md`)
Explicitly map each Channel A image by its exact input order (`参考图1` / `Image 1`, `参考图2` / `Image 2`) and clearly separate **what stays locked** from **what adapts**:

- **Product (`product`)**:
  > `严格以参考图1中的真实商品为主体，完整保留其外观轮廓、结构比例、核心配色、表面材质与包装上原有的标志/文字，不篡改、不替换商品形态；按本海报的布光方向、景深关系与构图骨架将其自然融入场景中。`
- **Portrait / Mascot (`portrait`)**:
  > `严格保留参考图1中人物的五官特征、神态与造型辨识度（或 IP 形象的比例与配色），按本海报的光影氛围、镜头裁切与前后景层次自然融入画面。`
- **Scene (`scene`)**:
  > `以参考图1中的实景空间/建筑为环境基底，保留核心地标结构与透视关系，按本海报的色调与光线氛围统一调色并留出清晰的文字层级空间。`
- **Style / Layout (`style_layout`)**:
  > `仅参考图1的视觉质感、构图张力与色彩氛围，将全部画面主体与排版文字完全替换为本次海报的新内容，绝不保留参考图1中的任何原有文字、商标或无关物件。没有对应新文案的栏目连同排版位置一并省略。`

*(Write the English equivalents when compiling an English poster prompt.)*

---

## 3. Channel B: Slot Reservation & Precision Compositing (`qr_code` & `strict_logo`)

### 3A. Prompt-Time Slot Reservation (Zero Ugly Blank Boxes)
Respect `references/prompt-recipe.md`'s Anti-Failure Rules—never write raw percentage blank boxes like `"右下角留 20% 空白"`. Instead, integrate the reserved slot as a **style-native physical carrier or clean typographic zone**:

1. **Reserving Space for `qr_code`**:
   - Choose a balanced low-conflict position (default: **bottom-right**; or **bottom-center** / **bottom-left** inside a footer strip/ticket stub to match the composition skeleton).
   - Describe a **flat, upright, high-contrast square card** whose material fits the style card:
     - *Dark / Commercial / Tech styles* (`dark-brush-impact`, `liquid-mineral-tech`, `cinematic-contrast`, `kinetic-action-type`): inside the bottom footer bar or bottom-right corner, a crisp flat pure-white rounded square card (`右下角底部信息栏右侧预留一块端正平整的纯白圆角正方形小卡片区域`).
     - *Editorial / Paper / Print styles* (`luxury-editorial`, `retro-kraft-collage`, `doodle-sticker-board`, `risograph-zine`, `envelope-card-suite`): a neat flat pure-white or crisp thin-bordered square ticket/card area (`底部票根栏右侧预留一块端正平整的纯白正方形卡片空位，边缘利落干净`).
     - *Glass / UI styles* (`glassmorphism-ui`): a clean solid white rounded square tile nested inside the bottom frosted-glass info bar.
   - **Mandatory Purity Command** (prevents AI from painting fake QR noise inside the box):
     > `该正方形卡片内部保持完全纯净、平整的纯白色留空，绝不在卡面内部绘制任何假二维码、点阵、网格、线条、图标或文字。`
   - If the user provided a scan prompt (e.g., `扫码报名` / `Scan to RSVP`), place it cleanly **to the left of or immediately beneath** the reserved square card—never inside it. Do **not** invent a scan caption if the user didn't provide one (or keep it strictly extractive).

2. **Reserving Space for `strict_logo`**:
   - Choose a clean header or footer corner (default: **top-left** or **top-right**, away from the QR slot).
   - Ensure that corner has an **uncluttered, visually quiet background** with strong luminance contrast against the logo's actual color (e.g., dark clean corner for a white logo; light clean corner for a dark logo; or a clean neutral bar if the logo is multi-colored).
   - **Mandatory Anti-Duplicate Command**:
     > `画面左上角（或指定角落）保持干净简洁、无杂乱线条或主标题遮挡，留作后期品牌标志置入区；模型绝不要自行绘制、拼写或编造任何品牌 Logo 或徽标图形。`

3. **Conditional Guardrail Footer (Replaces Part 4 in `prompts/poster.md` ONLY when Channel B is active)**:
   - **When `qr_code` is present** (no `strict_logo`):
     ```text
     画面文字仅使用双引号内的文案，逐字准确、清晰无乱码、每项只出现一次，不画引号，不把设计描述写成文字，不自行补写日期、年份、星期、时刻或落款；预留的纯白正方形卡面内部保持完全纯净空白，绝不由模型自行绘制假二维码、点阵或纹路；不添加水印、伪造标志或额外按钮。
     ```
   - **When `strict_logo` is present** (no `qr_code`):
     ```text
     画面文字仅使用双引号内的文案，逐字准确、清晰无乱码、每项只出现一次，不画引号，不把设计描述写成文字，不自行补写日期、年份、星期、时刻或落款；模型不自行绘制或编造任何品牌 Logo 或徽标，不添加二维码、水印或额外按钮。
     ```
   - **When both `qr_code` and `strict_logo` are present**:
     ```text
     画面文字仅使用双引号内的文案，逐字准确、清晰无乱码、每项只出现一次，不画引号，不把设计描述写成文字，不自行补写日期、年份、星期、时刻或落款；预留的纯白正方形卡面内部保持完全纯净空白，绝不由模型自行绘制假二维码或点阵；模型也不自行绘制或编造任何品牌 Logo 或徽标，不添加水印或额外按钮。
     ```

### 3B. Render Base Image to `poster_raw.png`
When **any Channel B asset** is active, save the image backend's output to:
`poster/{topic-slug}/poster_raw.png`
(Keep `poster_raw.png` untouched so you can re-composite or adjust placement instantaneously without re-calling the image backend.)

### 3C. Inspect & Composite Using `<skill_dir>/scripts/composite_overlay.py`
The built-in compositor script lives at `<skill_dir>/scripts/composite_overlay.py` (relative to `SKILL.md`) and requires only Python 3 + Pillow.

**Step 1 — Inspect `poster_raw.png` and render the coordinate grid:**
```bash
python3 <skill_dir>/scripts/composite_overlay.py inspect \
  poster/{topic-slug}/poster_raw.png \
  --grid poster/{topic-slug}/poster_grid.png
```
This prints JSON listing poster dimensions and any auto-detected reserved blank square card `candidates` (with `box_px`, `region_norm`, `brightness`, `squareness`, `confidence`), and saves a 0.1-step coordinate grid preview to `poster_grid.png`.

**Step 2 — Visually read `poster_grid.png` to confirm exact placement:**
- Open `poster_grid.png` with your image-reading tool.
- For **`qr_code`**:
  - If a red-boxed candidate (`#1`, `#2`, …) accurately frames the reserved blank QR card → use its exact `--box x,y,w,h` (or `--region x1,y1,x2,y2` with `--auto-snap`).
  - If the model left clean open space instead of a drawn white card (or drew faint junk inside the intended corner) → read the clean normalized coordinates directly from the `0.0–1.0` grid lines and pass `--region x1,y1,x2,y2 --no-snap` (make sure the region covers any stray placeholder marks cleanly and never touches nearby copy).
- For **`strict_logo`**:
  - Read the exact clean header/footer corner bounds from `poster_grid.png` and pass `--region x1,y1,x2,y2 --anchor top-left` (or `top-right`, `bottom-left`, etc.).

**Step 3 — Paste Channel B asset(s) onto `poster_raw.png` → `poster.png`:**
- **Single QR code**:
  ```bash
  python3 <skill_dir>/scripts/composite_overlay.py paste \
    --poster poster/{topic-slug}/poster_raw.png \
    --overlay /abs/path/to/qr.png \
    --out poster/{topic-slug}/poster.png \
    --type qr \
    --region 0.72,0.82,0.94,0.95
  ```
  *(Key QR flags: `--auto-snap` is on by default to snap snugly onto a detected reserved card; `--no-snap` pastes strictly inside `--region`; `--quiet-zone 0.08` guarantees a clean white scanning border; `--card-bg #FFFFFF` sets card color; `--radius <px>` matches poster corners; `--shadow` / `--no-shadow` toggles subtle drop shadow.)*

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
  *(Key Logo flags: preserves alpha transparency & aspect ratio; pass `--remove-bg` only if the user gave an opaque solid-box JPEG/PNG logo that needs background removal; if JSON output reports `"low_contrast_warning": true`, re-run with a subtle backing pill such as `--card-bg "#FFFFFFEE" --radius 14 --padding 0.16` or move to a cleaner contrasting corner.)*

- **Both Logo + QR code** (chain two calls):
  1. `poster_raw.png` + `logo.png` → `poster/{topic-slug}/poster_step1.png`
  2. `poster/{topic-slug}/poster_step1.png` + `qr.png` → `poster/{topic-slug}/poster.png`
  *(Delete temporary `poster_step1.png` and `poster_grid.png` after QA if desired, or keep `poster_raw.png` for easy tweaks.)*

**Step 4 — Check Script Verification Output:**
- For QR codes, check `"qr_verify"` in the JSON stdout (`"scannable": true` confirms OpenCV decoded the QR code directly from the final composited `poster.png`; note that circular WeChat mini-program codes cannot be decoded by standard QR decoders and should be verified visually).

---

## 4. Visual QA Additions (Step 6)

When inspecting the final `poster.png`, verify these extra items alongside standard copy/layout/craft checks:
1. **Channel A Fidelity (`product` / `portrait`)**: Compare `poster.png` against the original reference image. Confirm silhouette, proportions, key colors, packaging text, and facial/IP identity remain faithful and ungarbled.
2. **Channel B QR Integrity**: Confirm the QR code is crisp, unstretched, fully visible (zero edge clipping), surrounded by a clean quiet zone, free of AI fake-QR residue peeking around its border, and never overlaps poster typography.
3. **Channel B Logo Integrity**: Confirm crisp edges, natural aspect ratio, strong legibility against local background, and zero duplicate AI-drawn logo next to it.
4. **Fast Iteration Rule**: If `poster_raw.png` itself is strong and only the QR/logo size, position, radius, or backing needs adjustment, **re-run `composite_overlay.py` directly on `poster_raw.png`**—do not waste a full image regeneration. Regenerate `poster_raw.png` only if the base artwork has copy typos, subject distortion, or lacks a clean area for the overlay.
