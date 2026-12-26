---
name: poster-generator
description: Generates designer-grade posters, campaign key visuals, festival/holiday posters (Christmas, New Year, Spring Festival, Valentine's Day), event flyers, recruitment posters, and product visuals using pure Text-Only de-themed visual grammar cards (gene-vs-variable separation) with any image-generation capability available to the host agent, plus high-fidelity style/layout reference transfer and smart reference-image routing (img2img with visual DNA extraction for style/layout/product/portrait refs; slot reservation + precision post-compositing for QR codes and strict brand logos). Use when the user asks for 海报, 节日海报, 圣诞海报, 新年海报, 春节海报, 情人节海报, 活动主视觉, 招募海报, 产品海报, 宣传图, poster, holiday poster, flyer, or campaign key visual.
---

# Poster Generator

Generates production-ready, designer-grade posters using **Pure Text-Only De-Themed Visual Grammar Cards** (`references/styles/<style>.md`), **High-Fidelity Reference Visual DNA Transfer** (`reference-style`), and **any image-generation skill, MCP tool, or built-in renderer available to the host agent**.

## Core Design Paradigm: Gene vs. Variable Separation

To achieve high visual craft without template repetition or bundled image assets:

1. **Pure Text-Only by Default, Dual-Pipeline When User Supplies Images**: Never rely on bundled template reference images. When no user image is provided, run the pure text-only path unchanged. When the user supplies image(s) (style/layout refs, product photos, portraits, scenes, brand logos, or QR codes), inspect and route each image into **Channel A (Img2Img: style/layout, product, portrait, scene, logo)** or **Channel B (Clean Corner + Exact-Pixel Overlay: QR codes ONLY)** via `references/reference-assets.md`.
2. **Locked Style Genes (`references/styles/<id>.md` or Inspected Reference DNA)**:
   - Without a `style_layout` reference (or when `--style <catalog-id>` is explicitly locked), load enduring aesthetic genes from a de-themed catalog card: medium & tactile craft, typography skeleton, contrast grammar, and trigger anchors.
   - With a `style_layout` reference (and `--style` omitted / `auto` / `reference-style`), **the inspected reference image itself becomes your style/layout card**: extract its concrete visual DNA (medium, texture, color ratios, typography anatomy, composition skeleton, visual device) within the user's requested scope, and **never let an unrequested catalog card hijack it**.
3. **Open Theme Variables (Redesigned Fresh Per Brief)**: Derive only the dimensions left open by the brief and reference (design device, theme palette, composition skeleton, decorative restraint) so every poster fits its topic, copy density, and aspect ratio.

## Options & Defaults

| Option | Values / Default |
|---|---|
| `--style` | Any ID in `references/style-index.md` or `references/festivals/index.md`, `reference-style` for a supplied style/layout reference, or `auto` (if omitted with no style ref, shortlist 3–4 best matches and confirm once with the user) |
| `--festival` | Optional Festival Poster Mode (`christmas`, `new-year`, `spring-festival`, `valentine`); auto-detected for matching holiday briefs unless a general `--style` or `reference-style` is explicitly locked |
| `--aspect` | `3:4` (default), `9:16` (mobile/vertical), `2:3`, `4:5`, `1:1`, `16:9` (widescreen) |
| `--lang` | Defaults to the source brief's language (`zh`, `en`, `ja`, etc.) |
| `--backend` | Runtime-discovered image tool/model (if multiple exist and unspecified, confirm once with the user) |
| `--ref` | Optional user-supplied image path(s) (auto-routed by visual intent: style/layout/product/portrait/scene/logo → Channel A img2img; QR code → Channel B clean corner + post-composite) |

Check `.baoyu-skills/poster-generator/EXTEND.md` or `~/.baoyu-skills/poster-generator/EXTEND.md` (project before user) if present for user defaults (preferred style, aspect, language, or default image backend).

## Workflow

### Step 1: Extract & Lock Verbatim Copy
1. Save raw user input to `poster/{topic-slug}/source-{slug}.md` (2–4 word kebab-case slug).
2. Separate **verbatim visible copy** (headline, subheadline, bullet points, date/time/venue, price, brand) from **design instructions**.
3. **Hard Copy Rules**:
   - Preserve required text, numbers, names, capitalization, and punctuation verbatim. For a quote alone, typeset the quote alone. Keep any supplied attribution.
   - **Strict source-only briefs** (e.g., "只用以下文案", "Use only the supplied text", zero-invention rules): use each approved field once verbatim; never invent slogans, claims, features, URLs, or repeated footers; never change mixed case to all-caps. **Display line-break punctuation**: when a short display headline with an internal pause comma (`，` / `、` / `,`) is broken across two lines or two vertical columns (e.g., `一纸一折，飞向春天` → right column `一纸一折` + left column `飞向春天`), **omit the dangling mid-break comma** so no stray punctuation hangs off the column end (keep sentence-ending punctuation like `!`/`?` and full-sentence subtitle periods). If a brief asks for a headline and supporting line but supplies only a product/app name and description, use the exact name as headline and exact description as supporting copy, omitting unsupported sections completely.
   - **No-text briefs** (e.g., "不要任何文字", "no text"): include zero quoted copy in the prompt; if marks/stamps are also excluded ("不保留标记"), remove all seals, red squares, and badges as well.
   - Dates, years, weekdays and times must come from the brief or source content the user wants retained. Ignore examples, style references, file metadata and the generation date. Keep the supplied precision. A day does not imply a showtime.
   - For New Year and Spring Festival, resolve the celebration year and zodiac in Step 2A. A computed year guides the artwork. Print it only if supplied as copy or the user explicitly requests a year mark. Never invent event dates, locations, prices, product specifications, credits, people, logos, QR codes, or clickable UI buttons/pills.
   - CTA is extractive-only: include it only if explicitly provided in the brief, rendered as ordinary static poster typography (never a clickable button).
4. **Reference Assets (Conditional — Skip if No User Image Was Provided)**:
   - If the user attached or passed any image(s) (`--ref`), **read `references/reference-assets.md` now** before Step 2. Visually inspect each image together with the brief and classify it into **Channel A (Img2Img: `product`, `portrait`, `scene`, `style_layout`, `strict_logo`)** or **Channel B (Exact-Pixel Overlay: `qr_code` ONLY)**.
   - **Never pass `qr_code` to the image backend** (models distort QR modules and break scanning; QR codes are always composited afterward via `composite_overlay.py`). **Pass ALL supplied brand logos (`strict_logo`) directly to the image backend as Channel A references**, preserving exact outer contour, backing, symbol strokes, wordmark spelling, and colors.
   - **Logo ≠ Main Visual**: A supplied `strict_logo` or app icon is a **brand identity mark**, never a giant blown-up hero visual—keep logos at a refined, tasteful brand-mark scale (typically ~14%–28% of poster width; never stretch a logo across 60–90% of the canvas to fill empty space).
   - Distinguish genuine product/app visuals from reference examples of other products. If a brief forbids fabricating app UI/screenshots and none were supplied, **never invent interface elements** (no fake dashboards, charts, search bars, buttons, navigation tabs, wireframes, or feature pills). When the layout reference uses a hand-held smartphone or device frame as its app-launch hero, keep that clean physical device stage with a **pure solid-color brand splash screen** displaying only the official logo at realistic app-icon scale (zero invented UI chrome); otherwise let an authentic topic visual or disciplined typography carry the main visual while keeping the logo at brand-mark scale.
   - If no user image was provided, skip `references/reference-assets.md` completely and follow the Pure Text-Only path unchanged.

### Step 2: Style Selection & Image Backend Discovery

#### 2A. Decide the Visual Style (Style Reference First → Festival Mode → General 4-Dimension Rubric)
- **Style / Layout Reference Mode (Check FIRST whenever a `style_layout` image is present)**:
  - If the user supplied one or more `style_layout` images and `--style` is omitted, `auto`, or `reference-style` → **lock `--style reference-style` immediately**, even in mixed multi-image sets or layout-only briefs.
  - **Anti-Hijack Rule**: In `reference-style` mode, **DO NOT read `references/style-index.md` or any `references/styles/*.md` card**. Reading a catalog card leaks foreign motifs, colors, and typography that destroy fidelity to the user's reference. Still apply Festival timing rules only if the brief itself is a New Year / Spring Festival holiday poster.
  - If the user *explicitly* locked a catalog `--style <id>` alongside a `style_layout` image → keep that catalog ID locked and borrow ONLY the explicitly requested cue (e.g., headline placement) from the reference.

- **Festival Poster Mode (Conditional — Check Next)**:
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
- A resolved `style_layout` (`reference-style`) counts as an explicit style choice; do not propose unrelated catalog alternatives.
- If both **style** and **image backend** are already clear (explicitly requested, `reference-style`, set in `EXTEND.md`, or only 1 backend exists and user asked to auto-decide) → **proceed directly without asking**.
- Otherwise, ask **one concise combined confirmation** before rendering:
  1. **Style** (if unspecified): propose **3–4 distinct candidate styles** from the active festival pack (in Festival Mode) or `references/style-index.md` (in General Mode), mark the top match `(Recommended)`, and give a 1-line reason for each tied to the brief's tone, subject, and copy density.
  2. **Image Backend** (only if multiple image tools/models are available and unspecified): list the discovered options and ask which to use.
  3. **Aspect Ratio & Language**: state the inferred defaults so the user can adjust if desired.

### Step 3: Load Style Genes (Catalog Card OR Reference Visual DNA) & Resolve Variables
1. **In `reference-style` mode**:
   - Do **not** read a catalog style card. Instead, follow `references/reference-assets.md` Section 2B–2C to lock the exact **Reference Scope** (Full Style+Layout / Style-Only Cross-Aspect / Layout-Only / Multi-Ref Split / Palette-Only) and run the **Reference Visual DNA Extraction**:
     - When Python is available, run `python3 <skill_dir>/scripts/analyze_reference.py <ref_image> --grid poster/{topic-slug}/ref1_grid.png` on each `style_layout` image and inspect BOTH the JSON facts (exact palette with small accents, surface grain, edge border, top/lower alignment balance, edge bleeds, open space zones) AND the coordinate-gridded image (`ref1_grid.png`).
     - Extract all locked dimensions inside the user's scope: medium & surface craft, **exact reference color palette & area ratios (preserved by default unless the user explicitly specifies a different/brand palette — never replace with a new topic palette!)**, lighting/contrast, typography anatomy (alignment axis, direction/tilt/columns, letterform, line count, ink treatment), composition skeleton & bleed/negative space, signature visual device, and clean logo-vs-hero separation.
   - Read `references/art-direction.md` only for choices left open by the reference and brief.
2. **In General Mode / Festival Mode**:
   - In General Mode, read `references/styles/<style>.md` to load its **Locked Genes**, **Open Theme Variables**, and **Trigger Anchors**. In Festival Mode use the selected section in `references/festivals/<festival-id>.md` for medium, action and typography. Apply the festival index's composition and copy checks.
   - Read `references/art-direction.md` and lock the **4 Dynamic Variables** freshly for this brief:
     - **Design Device** (one memorable visual interaction between subject and message)
     - **Theme Palette** (tailored to the topic, respecting the card's contrast rule)
     - **Composition Skeleton** (adapted to `--aspect` and copy density)
     - **Information & Decoration Plan** (what goes where, and what NOT to add)

Treat every field on a card or reference as conditional. Match each layout instruction to actual copy in Part 3. Remove the entire instruction for a missing field, including its position, type treatment and placeholder. Redistribute its space cleanly to the surviving subject or typography.

### Step 4: Compile Text-Only Prompt → `poster/{topic-slug}/prompts/poster.md`
Follow `references/prompt-recipe.md` strictly (write **only the raw image-generation prompt** into `prompts/poster.md`—never include `# Poster Prompt` titles or Markdown planning notes that would leak into the image backend):
- **When `style_layout` is active**: follow the **Reference-Style Prompt Blueprint** in `references/prompt-recipe.md` (using the exact 1-based Channel A image numbers `参考图1`, `参考图2`, … excluding Channel B overlays). Mirror EVERY locked visual gene concretely in positive visual language so the prompt text and reference image reinforce each other; never rely on vague "沿用图1风格" alone, and never enumerate excluded reference objects even in negation.
- **Otherwise (Catalog / Pure Text-Only)**: follow the **Standard 4-Part Prompt Blueprint**:
  1. **Opening Line**: `一张【题材】海报，【风格名】——` (anchors medium immediately).
  2. **Gene + Variable Scene Block**: Concrete positive description of medium, tactile cues, theme palette, composition skeleton, subject action/crop/bleed, lighting, and purposeful 2nd-layer details. Weave in the style card's de-themed trigger anchors naturally. Avoid percentage coordinates for blank boxes.
  3. **Verbatim Copy Block (Native Typography)**: List every visible text item inside `“双引号”` (or `"..."`) paired with explicit position + typography/color treatment (e.g., `顶部一整行顶天立地冷银白超粗大字：“午夜噪浪”`).
  4. **Guardrail Footer**: Close with orientation/aspect and the strict verbatim-text guardrail. *(If Channel A or Channel B reference assets are active, apply the fidelity directives, slot-reservation phrasing, and conditional guardrail footer from `references/reference-assets.md`.)*

### Step 5: Pre-Render Check, Render & Composite Overlays
Before each render, verify every supplied copy group including spelling, case, punctuation, repeated numbers and units. For a `style_layout` brief, double-check against your extracted Reference Visual DNA that headline alignment (left/center/right), reading direction/tilt/column count, color proportions, hero footprint/bottom-reach, and Channel A image numbering all match the reference's requested scope with zero drift. When Python is available, run:

```sh
python3 <skill_dir>/scripts/check_timing.py source-{slug}.md prompts/poster.md
```

Add `--strict-copy` for supplied-wording-only briefs, `--no-screen-source` when genuine app screenshots are required and fabricated UI must be blocked, `--retained-copy <file>` for edits preserving specific reference text, and `--celebration-year YYYY` only for an explicitly requested year mark resolved in Step 2A. If flagged, fix all reported issues together in one edit and recheck. Never invent copy to satisfy the check.

Render the checked `prompts/poster.md` with the selected image backend.
- Map `--aspect` to the aspect ratio or pixel resolution supported by that backend (for pixel-based backends: `9:16 → 1152x2048`, `3:4 → 1536x2048`, `2:3 → 1365x2048`, `4:5 → 1600x2000`, `1:1 → 2048x2048`, `16:9 → 2048x1152`, or the closest supported equivalent).
- Pass **only Channel A** reference image(s) (`style_layout`, `product`, `portrait`, `scene`, `strict_logo`) in the exact 1-based order referenced in `prompts/poster.md`. Never pass `qr_code` (Channel B) to the image backend.
- **No `qr_code` (Channel B) present**: save the rendered output directly to `poster/{topic-slug}/poster.png`.
- **`qr_code` (Channel B) present**:
  1. Save the rendered base poster to `poster/{topic-slug}/poster_raw.png` (keep the target QR corner clean and unobstructed using natural poster background—never paint a white placeholder box for QR codes).
  2. Run `<skill_dir>/scripts/composite_overlay.py inspect` (with `--anchor` and `--grid`) to auto-score unobstructed `suggested_qr_slots` (`S#1`) and visually verify alignment on `poster_grid.png`.
  3. Run `<skill_dir>/scripts/composite_overlay.py paste --type qr` to composite the exact-pixel QR code (with its own single crisp tight `#FFFFFF` quiet zone, ~15%–18% width, zero extra outer box) onto `poster_raw.png` → `poster/{topic-slug}/poster.png` (following `references/reference-assets.md` Section 3C).

### Step 6: Mandatory Visual QA & Delivery
1. **Inspect the generated `poster.png`** with an image-reading tool. Check:
   - **Copy accuracy**: Every Chinese/English character, digit, case, and punctuation mark matches the brief with zero typos, dropped commas, or duplicated characters. Inspect small print, props and margins for extra dates, times, credits, stamps, or signatures.
   - **Reference Style & Layout Fidelity (Mandatory side-by-side check whenever `--ref` was provided)**: Compare `poster.png` directly beside the reference image(s) using the 5-point Reference QA checklist in `references/reference-assets.md` Section 4 (Style/Medium Twin test, Layout/Alignment/Scale test, Scope Hygiene, Verbatim Copy, and Asset/QR/Logo Fidelity).
   - **Festival posters**: In a thumbnail of the same render, can you recognize the holiday and the brief's subject from the image, and read the headline? At full size, verify the action and material details, plus any year, price and date. Reject unintended year labels or zodiac symbols.
   - **Layout & legibility**: No unintended subject-over-text occlusion, strong contrast on small copy, clean margins/bleed.
   - **Craft**: Matches the card's or reference's tactile medium and surface craft; zero invented QR codes, watermarks, or fake UI buttons.
2. If any defect is found: if only Channel B placement/sizing/backing needs tuning, re-run `composite_overlay.py` directly on `poster_raw.png`; if a single object's scale/position drifted on an otherwise faithful render, either run a targeted image edit on `poster.png` or fix the exact root cause in `prompts/poster.md` and regenerate once (max 2 renders per poster by default).
3. Deliver the final clickable path to `poster/{topic-slug}/poster.png` and a brief summary (style card or `reference-style` scope used, chosen variables, reference-asset routing if any, aspect ratio, and image backend used).

## Output Structure

```text
poster/{topic-slug}/
├── source-{slug}.md
├── ref1_grid.png         # optional coordinate grid from analyze_reference.py
├── prompts/poster.md
├── poster_raw.png        # only when Channel B (QR code) compositing is used
└── poster.png
```
