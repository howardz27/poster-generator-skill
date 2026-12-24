---
name: poster-generator
description: Generates designer-grade posters, campaign key visuals, festival/holiday posters (Christmas, New Year, Spring Festival, Valentine's Day), event flyers, recruitment posters, and product visuals using pure Text-Only de-themed visual grammar cards (gene-vs-variable separation) with any image-generation capability available to the host agent, plus smart reference-image routing (img2img for product/portrait/style refs; slot reservation + precision post-compositing for QR codes and strict brand logos). Use when the user asks for 海报, 节日海报, 圣诞海报, 新年海报, 春节海报, 情人节海报, 活动主视觉, 招募海报, 产品海报, 宣传图, poster, holiday poster, flyer, or campaign key visual.
---

# Poster Generator

Generates production-ready, designer-grade posters using **Pure Text-Only De-Themed Visual Grammar Cards** (`references/styles/<style>.md`) and **any image-generation skill, MCP tool, or built-in renderer available to the host agent**.

## Core Design Paradigm: Gene vs. Variable Separation

To achieve high visual craft without template repetition or bundled image assets:

1. **Pure Text-Only by Default, Dual-Pipeline When User Supplies Images**: Never rely on bundled template reference images. When no user image is provided, run the pure text-only path unchanged. When the user supplies image(s) (product photos, portraits, style refs, QR codes, or strict brand logos), inspect and route each image into **Channel A (Img2Img)** or **Channel B (Reserve Slot + Precision Overlay)** via `references/reference-assets.md`.
2. **Locked Style Genes (`references/styles/<id>.md`)**: Each visual grammar card is **de-themed** (not locked to a single industry) and specifies only the enduring aesthetic genes:
   - **Medium & Tactile Craft** (e.g., hard side-lit macro photography + dry ink brushstrokes, risograph 3-color soy-ink overprint, translucent frosted glass UI)
   - **Typography Skeleton** (e.g., ultra-condensed distressed display type, Swiss grid grotesque, dry-brush vertical calligraphy)
   - **Contrast & Material Grammar** (e.g., deep dark ground + 1 saturated primary accent + 1 sharp highlight)
   - **Trigger Anchors**: High-precision, de-themed craft & composition phrases ready to weave directly into the image prompt.
3. **Open Theme Variables (Redesigned Fresh Per Brief)**: For every new poster, derive these freshly from the user's topic, copy density, and aspect ratio so two posters using the same style card never look like swapped templates:
   - **Design Device (设计装置)**: A content-specific visual concept transforming the subject (not a generic stock object).
   - **Theme Palette**: Color harmony grounded in the topic rather than a hardcoded card palette.
   - **Composition Skeleton**: Chosen to fit copy length and aspect ratio (diagonal impact, top-bottom sandwich, left-right clash, centered eruption, framed card, etc.).
   - **Decorative Restraint**: Only add badges, price frames, specs, or stamps when the brief's actual information calls for them.

## Options & Defaults

| Option | Values / Default |
|---|---|
| `--style` | Any ID in `references/style-index.md` or `references/festivals/index.md` (if omitted, shortlist 3–4 best matches and confirm once with the user) |
| `--festival` | Optional Festival Poster Mode (`christmas`, `new-year`, `spring-festival`, `valentine`); auto-detected for matching holiday briefs unless a general `--style` is explicitly locked |
| `--aspect` | `3:4` (default), `9:16` (mobile/vertical), `2:3`, `4:5`, `1:1`, `16:9` (widescreen) |
| `--lang` | Defaults to the source brief's language (`zh`, `en`, `ja`, etc.) |
| `--backend` | Runtime-discovered image tool/model (if multiple exist and unspecified, confirm once with the user) |
| `--ref` | Optional user-supplied image path(s) (auto-routed by visual intent: product/portrait/style → img2img; QR code/strict logo → reserve slot + post-composite) |

Check `.baoyu-skills/poster-generator/EXTEND.md` or `~/.baoyu-skills/poster-generator/EXTEND.md` (project before user) if present for user defaults (preferred style, aspect, language, or default image backend).

## Workflow

### Step 1: Extract & Lock Verbatim Copy
1. Save raw user input to `poster/{topic-slug}/source-{slug}.md` (2–4 word kebab-case slug).
2. Separate **verbatim visible copy** (headline, subheadline, bullet points, date/time/venue, price, brand) from **design instructions**.
3. **Hard Copy Rules**:
   - Preserve required text, numbers, names, and punctuation verbatim. For a quote alone, typeset the quote alone. Keep any supplied attribution.
   - Dates, years, weekdays and times must come from the brief or source content the user wants retained. Ignore examples, style references, file metadata and the generation date. Keep the supplied precision. A day does not imply a showtime.
   - For New Year and Spring Festival, resolve the celebration year and zodiac in Step 2A. Only the eligible four-digit year may supplement the supplied copy. Never invent event dates, prices, people, logos, QR codes, or clickable UI buttons/pills.
   - CTA is extractive-only: include it only if explicitly provided in the brief, rendered as ordinary static poster typography (never a clickable button).
4. **Reference Assets (Conditional — Skip if No User Image Was Provided)**:
   - If the user attached or passed any image(s) (`--ref`), **read `references/reference-assets.md` now** before Step 2. Visually inspect each image together with the brief and classify it into **Channel A (Img2Img: `product`, `portrait`, `scene`, `style_layout`)** or **Channel B (Exact-Pixel Overlay: `qr_code`, `strict_logo`)**.
   - Never pass `qr_code` or `strict_logo` to the image-generation model. If no user image was provided, skip this step completely and follow the Pure Text-Only path unchanged.

### Step 2: Style Selection & Image Backend Discovery

#### 2A. Decide the Visual Style (Festival Mode First, Otherwise 4-Dimension Rubric)
- **Festival Poster Mode (Conditional — Check First)**:
  - **Before designing a New Year or Spring Festival poster**, including an explicit `ny-*` or `cny-*` style or a holiday brief with a general style, read [the timing rules](references/festivals/timing.md). Use `python3 <skill_dir>/scripts/festival_year.py` with the appropriate `new-year` or `spring-festival` argument. Use the actual local date and pass any explicit target year or zodiac as directed there. Honor explicit years, animals and exclusions. Resolve the year being welcomed, independently of the event date. Use the matching zodiac for Spring Festival greetings. Apply the rules for visible years and locked copy before compiling. Skip this for catalog requests.
  - Check the style ID **before** the topic. Even without holiday words, `xmas-*` → `christmas`, `ny-*` → `new-year`, `cny-*` → `spring-festival`, `val-*` → `valentine` are Festival Mode. Verify the exact ID in the festival index. An explicit ID from the 30 general styles stays in General Mode even on holidays.
  - Otherwise enter Festival Mode for `--festival`, an explicit request for 节日海报模式 / festival mode, or a supported holiday **theme**. A date alone, music festival or incidental seasonal mention is insufficient.
  - Read [the festival index](references/festivals/index.md) and **only the matching pack** (14 Spring Festival styles, 10 per other holiday). For a catalog request, list the requested styles and IDs without rendering. For a poster request, shortlist by use case before choosing a medium. Honor an explicit style directly. Otherwise recommend the best fit for the subject, tone and amount of copy, offering contrasting alternatives in Step 2C. If asked to auto-select, choose directly.
  - For unsupported holidays or ordinary posters use General Mode. Resolve ambiguous New Year briefs per the index. If the mode alone is given, establish the holiday before choosing a pack.

- **General Mode (4-Dimension Matching Rubric)**:
  Read `references/style-index.md` (30 de-themed styles) and evaluate the user's brief along **4 dimensions**:
1. **Copy Density & Structure**:
   - *Sparse / Hero-first* (title + 1–2 lines) → `dark-brush-impact`, `kinetic-action-type`, `quiet-window-luxury`, `japanese-ma-minimal`, `cinematic-contrast`, `surreal-macro-scale`, `botanical-stamp-pun`
   - *Medium / Editorial* (title + subhead + 2–3 blocks) → `luxury-editorial`, `magazine-type-layer`, `editorial-hero-photo`, `glassmorphism-ui`, `liquid-mineral-tech`, `retro-futurism`, `risograph-zine`, `graphic-brutalism`
   - *Dense / Structured* (lists, schedules, rules, multi-stop routes, formal agenda) → `doodle-sticker-board`, `pop-burst-commercial`, `retro-kraft-collage`, `object-map-route`, `torn-horizon-travel`, `envelope-card-suite`
2. **Primary Visual Subject**:
   - *Product / Food / Physical Object* → `editorial-hero-photo`, `dark-brush-impact`, `quiet-window-luxury`, `object-map-route`, `inflatable-transparent-pop`
   - *Human Portrait / Action / Stage* → `magazine-type-layer`, `kinetic-action-type`, `cinematic-contrast`
   - *Tech / UI / Software / Hardware* → `glassmorphism-ui`, `liquid-mineral-tech`, `retro-futurism`, `graphic-brutalism`
   - *Culture / Travel / Seasonal / Eastern* → `ink-wash-editorial`, `narrative-scroll-paint`, `japanese-ma-minimal`, `watercolor-field-notes`, `torn-horizon-travel`, `cutout-layer-reveal`, `envelope-card-suite`
   - *Conceptual / Advocacy / Community / Playful* → `screenprint-silhouette`, `surreal-macro-scale`, `botanical-stamp-pun`, `masked-letter-window`, `tactile-clay-diorama`, `gouache-storybook`, `doodle-sticker-board`
3. **Emotional Energy & Tone**:
   - *Loud / Energetic / Promotional* → `pop-burst-commercial`, `dark-brush-impact`, `kinetic-action-type`, `inflatable-transparent-pop`, `graphic-brutalism`
   - *Rational / Avant-garde / Exhibition* → `risograph-zine`, `luxury-editorial`, `magazine-type-layer`, `graphic-brutalism`
   - *Quiet / Poetic / Refined* → `quiet-window-luxury`, `japanese-ma-minimal`, `ink-wash-editorial`, `watercolor-field-notes`, `envelope-card-suite`
   - *Warm / Handmade / Friendly* → `gouache-storybook`, `tactile-clay-diorama`, `retro-kraft-collage`, `doodle-sticker-board`
4. **Channel & Aspect Fit**: Match the brief's target channel (e.g., mobile/Moments/stories → `9:16`, social/print → `3:4`, banner/keynote → `16:9`).

#### 2B. Discover Available Image-Generation Backends
Inspect the host agent's available tools, skills, and MCP servers for image-generation capabilities (do **not** assume any specific skill or model is installed):
- **User specified `--backend` or `EXTEND.md` sets a default** → use it directly.
- **Channel A reference images present** → prefer a discovered backend that supports image-to-image / reference-image input (if none supports it, inform the user instead of silently dropping the reference image).
- **Exactly 1 image-generation tool/model is available** → use it directly.
- **Multiple image-generation tools/models are available** (and unspecified) → include backend selection in the single combined confirmation below.
- **No image-generation tool is available** → still complete Steps 1–4, save `poster/{topic-slug}/prompts/poster.md`, and report the prompt path so the user can render externally or install an image tool.

#### 2C. Single Combined Confirmation (At Most Once)
- If both **style** and **image backend** are already clear (explicitly requested, set in `EXTEND.md`, or only 1 backend exists and user asked to auto-decide) → **proceed directly without asking**.
- Otherwise, ask **one concise combined confirmation** before rendering:
  1. **Style** (if unspecified): propose **3–4 distinct candidate styles** from the active festival pack (in Festival Mode) or `references/style-index.md` (in General Mode), mark the top match `(Recommended)`, and give a 1-line reason for each tied to the brief's tone, subject, and copy density.
  2. **Image Backend** (only if multiple image tools/models are available and unspecified): list the discovered options and ask which to use.
  3. **Aspect Ratio & Language**: state the inferred defaults so the user can adjust if desired.

### Step 3: Read Style Card & Decide 4 Dynamic Variables
1. In General Mode, read `references/styles/<style>.md`. Keep its medium and type, choose one visual relationship suited to the brief and specify how the title and facts fit that image. In Festival Mode use the selected section in `references/festivals/<festival-id>.md` for medium, action and typography. Apply the festival index’s composition and copy checks.
2. Read `references/art-direction.md` and lock the **4 Dynamic Variables** freshly for this brief:
   - **Design Device** (one memorable visual interaction between subject and message)
   - **Theme Palette** (tailored to the topic, respecting the card's contrast rule)
   - **Composition Skeleton** (adapted to `--aspect` and copy density)
   - **Information & Decoration Plan** (what goes where, and what NOT to add)

Treat every field on a card as conditional. Match each layout instruction to actual copy in Part 3. Remove the entire instruction for a missing field, including its position, type treatment and placeholder. Let the image fill the space.

### Step 4: Compile Text-Only Prompt → `poster/{topic-slug}/prompts/poster.md`
Follow `references/prompt-recipe.md` strictly (write **only the raw image-generation prompt** into `prompts/poster.md`—never include `# Poster Prompt` titles or Markdown planning notes that would leak into the image backend):
1. **Opening Line**: `一张【题材】海报，【风格名】——`. Use Chinese scene direction even for English copy, following the recipe.
2. **Gene + Variable Scene Block**: Concrete positive description of medium, tactile cues, theme palette, composition skeleton, subject action/crop/bleed, lighting, and purposeful 2nd-layer details. Use the card's material and composition cues once. Avoid percentage coordinates and avoid "leave giant empty blank boxes".
3. **Verbatim Copy Block (Native Typography)**: List every visible text item inside `“双引号”` (or `"..."`) paired with explicit position + typography/color treatment (e.g., `顶部一整行顶天立地冷银白超粗大字：“午夜噪浪”`).
4. **Guardrail Footer**: Close with orientation/aspect and the strict verbatim-text guardrail. *(If Channel A or Channel B reference assets are active, apply the fidelity directives, slot-reservation phrasing, and conditional guardrail footer from `references/reference-assets.md`.)*

### Step 5: Render with Discovered Image Backend (and Composite Overlays if Present)
Before each render, compare both quoted copy and unquoted scene/layout instructions with the approved source. When Python is available, run this check from the poster output folder, substituting the actual paths.

```sh
python3 <skill_dir>/scripts/check_timing.py source-{slug}.md prompts/poster.md
```

For an edit or redesign, pass only transcribed copy the user wants to keep via `--retained-copy <file>`. Add `--celebration-year YYYY` only when Step 2A permits printing the resolved year. If flagged, remove unsupported instructions or values and check again. Review ambiguous matches against the source, preserving legitimate content. Without Python, do the same check manually. Never add copy to satisfy the check.

Render the checked `prompts/poster.md` with the selected image backend.
- Map `--aspect` to the aspect ratio or pixel resolution supported by that backend (for pixel-based backends: `9:16 → 1152x2048`, `3:4 → 1536x2048`, `2:3 → 1365x2048`, `4:5 → 1600x2000`, `1:1 → 2048x2048`, `16:9 → 2048x1152`, or the closest supported equivalent).
- Pass **only Channel A** reference image(s) (product/portrait/scene/style refs) in the exact order referenced in `prompts/poster.md`. Never pass Channel B (`qr_code`, `strict_logo`) to the image backend.
- **No Channel B overlays**: save the rendered output directly to `poster/{topic-slug}/poster.png`.
- **Channel B overlays present (`qr_code` and/or `strict_logo`)**:
  1. Save the rendered base poster to `poster/{topic-slug}/poster_raw.png`.
  2. Run `<skill_dir>/scripts/composite_overlay.py inspect` (with `--grid`) to locate the reserved slot(s) and visually confirm coordinates on `poster_grid.png`.
  3. Run `<skill_dir>/scripts/composite_overlay.py paste` to composite the exact-pixel QR code and/or strict brand logo onto `poster_raw.png` → `poster/{topic-slug}/poster.png` (following `references/reference-assets.md` Section 3C).

### Step 6: Mandatory Visual QA & Delivery
1. **Inspect the generated `poster.png`** with an image-reading tool. Check:
   - **Copy accuracy**: Every Chinese/English character, digit, and punctuation mark matches the brief with zero typos or duplicated words. Inspect small print, props and margins for extra dates, times, credits or signatures even when the requested text is correct.
   - **Layout & legibility**: No unintended subject-over-text occlusion, strong contrast on small copy, clean margins/bleed.
   - **Craft**: Matches the card's tactile medium and trigger anchors; zero invented QR codes, watermarks, or fake UI buttons.
   - **General posters**: View a scaled-down copy of the same render at phone thumbnail size and identify the main silhouette, the headline and their connection. Check the card’s distinguishing detail at full size. If the subject disappears behind type or the facts collapse into fine print, fix the layer order or reflow the copy.
   - **Festival posters**: In a thumbnail of the same render, can you recognize the holiday and the brief’s subject from the image, and read the headline? At full size, verify the action and material details, plus any year, price and date. For New Year and Spring Festival, check the target year against the event date and verify any zodiac artwork. Reject unintended year labels or zodiac symbols.
   - **Reference Assets (if provided)**: Channel A subject matches the original reference faithfully; Channel B QR code / brand logo is crisp, unclipped, high-contrast, properly seated in its reserved slot with clean quiet zone and zero fake-QR/duplicate-logo residue.
2. If any defect is found: if only Channel B placement/sizing/backing needs tuning, re-run `composite_overlay.py` directly on `poster_raw.png`; otherwise diagnose the exact root cause in `prompts/poster.md`, fix it, and regenerate once. Keep both versions and their prompts for comparison. Stop after two images total per poster by default. Deliver the stronger version with its matching prompt and flag unresolved defects.
3. Deliver the final clickable path to `poster/{topic-slug}/poster.png` and a brief summary (style card used, chosen variables, reference-asset routing if any, aspect ratio, and image backend used).

## Output Structure

```text
poster/{topic-slug}/
├── source-{slug}.md
├── prompts/poster.md
├── poster_raw.png        # only when Channel B (QR / strict logo) compositing is used
└── poster.png
```
