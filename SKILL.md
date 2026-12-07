---
name: poster-generator
description: Generates designer-grade posters, campaign key visuals, event flyers, recruitment posters, and product visuals using pure Text-Only de-themed visual grammar cards (gene-vs-variable separation) rendered with MiniMax H3 via image-gen. Use when the user asks for 海报, 活动主视觉, 招募海报, 产品海报, 宣传图, poster, flyer, or campaign key visual.
---

# Poster Generator

Generates production-ready, designer-grade posters using **Pure Text-Only De-Themed Visual Grammar Cards** (`references/styles/<style>.md`) and **`image-gen` (`-m h3` / MiniMax H3)** by default.

## Core Design Paradigm: Gene vs. Variable Separation

To achieve high visual craft without template repetition or image-asset maintenance:

1. **Pure Text-Only by Default**: Never rely on bundled template reference images. Only pass `-i` when the user explicitly provides a product photo, portrait, or style reference image they want used.
2. **Locked Style Genes (`references/styles/<id>.md`)**: Each visual grammar card is **de-themed** (not locked to a single industry) and specifies only the enduring aesthetic genes:
   - **Medium & Tactile Craft** (e.g., hard side-lit macro photography + dry ink brushstrokes, aged kraft halftone screenprint, layered cotton paper relief)
   - **Typography Skeleton** (e.g., ultra-condensed distressed display type, geometric grotesque sandwich type, dry-brush vertical calligraphy)
   - **Contrast & Material Grammar** (e.g., deep dark ground + 1 saturated primary accent + 1 sharp highlight)
   - **Trigger Anchors**: High-precision, de-themed craft & composition phrases ready to weave directly into the image prompt.
3. **Open Theme Variables (Decided Fresh Per Brief)**: For every new poster, derive these freshly from the user's topic, copy density, and aspect ratio so two posters using the same style card never look like swapped templates:
   - **Design Device (设计装置)**: A content-specific visual concept transforming the subject (not a generic stock object).
   - **Theme Palette**: Color harmony grounded in the topic rather than a hardcoded card palette.
   - **Composition Skeleton**: Chosen to fit copy length and aspect ratio (diagonal impact, top-bottom sandwich, left-right clash, centered eruption, framed card, etc.).
   - **Decorative Restraint**: Only add badges, price frames, specs, or stamps when the brief's actual information calls for them.

## Options & Defaults

| Option | Values / Default |
|---|---|
| `--style` | Any ID in `references/style-index.md` (auto-selected from brief if omitted) |
| `--aspect` | `3:4` (default, `1536x2048`), `2:3` (`1440x2160`), `9:16` (`1296x2304`), `1:1` (`1792x1792`), `4:5` (`1600x2000`), `16:9` (`2304x1296`) |
| `--lang` | Defaults to the source brief's language (`zh`, `en`, `ja`, etc.) |
| `--backend` | Defaults to `h3` (`MiniMax-H3-Image`) via `image-gen`; user may override (e.g. `5.0flash`, `5.0pro`, `gpt-image-2`) |
| `--ref` | Optional user-supplied image path(s) to pass via `-i` |

Check `.baoyu-skills/poster-generator/EXTEND.md` or `~/.baoyu-skills/poster-generator/EXTEND.md` (project before user) if present for user overrides. Proceed directly without asking confirmation for a usable brief; only ask if a critical fact (date, venue, brand, price) is genuinely ambiguous or missing when required.

## Workflow

### Step 1: Extract & Lock Verbatim Copy
1. Save raw user input to `poster/{topic-slug}/source-{slug}.md` (2–4 word kebab-case slug).
2. Separate **verbatim visible copy** (headline, subheadline, bullet points, date/time/venue, price, brand) from **design instructions**.
3. **Hard Copy Rules**:
   - Preserve required text, numbers, names, and punctuation verbatim.
   - Never invent dates, prices, people, logos, QR codes, or clickable UI buttons/pills.
   - CTA is extractive-only: include it only if explicitly provided in the brief, rendered as ordinary static poster typography (never a clickable button).

### Step 2: Select Visual Grammar Card & Decide Variables
1. Read `references/style-index.md` to choose the best visual grammar card (or honor `--style`), then read `references/styles/<style>.md`.
2. Read `references/art-direction.md` and lock the **4 Dynamic Variables** for this specific brief:
   - **Design Device** (one memorable visual interaction between subject and message)
   - **Theme Palette** (tailored to the topic, respecting the card's contrast rule)
   - **Composition Skeleton** (adapted to `--aspect` and copy density)
   - **Information & Decoration Plan** (what goes where, and what NOT to add)

### Step 3: Compile Text-Only Prompt → `poster/{topic-slug}/prompts/poster.md`
Follow `references/prompt-recipe.md` strictly:
1. **Opening Line**: `一张【题材】海报，【风格名】——` (anchors medium immediately).
2. **Gene + Variable Scene Block**: Concrete positive description of medium, tactile cues, theme palette, composition skeleton, subject action/crop/bleed, lighting, and purposeful 2nd-layer details. Avoid percentage coordinates and avoid "leave giant empty blank boxes".
3. **Verbatim Copy Block (Native Typography)**: List every visible text item inside `“双引号”` paired with explicit position + typography/color treatment (e.g., `顶部一整行顶天立地冷银白超粗磨损大字：“午夜噪浪”`).
4. **Guardrail Footer**: Close with orientation/aspect and the strict verbatim-text guardrail.

### Step 4: Render via `image-gen` (Default: MiniMax H3)
Invoke `image-gen`'s `scripts/seedream.py` directly (default `-m h3`):

```bash
python3 ~/.claude/skills/image-gen/scripts/seedream.py \
  -m h3 \
  -p "$(cat poster/{topic-slug}/prompts/poster.md)" \
  -s 1536x2048 \
  -o poster/{topic-slug} \
  --prefix poster
```

- Pass `-m <backend>` if the user overrode `--backend`.
- Pass `-i <path>` only if the user explicitly supplied a reference/product image.
- Map `--aspect` to the exact `宽x高` pixel size table above.

### Step 5: Mandatory Visual QA & Delivery
1. **Inspect the generated `poster.png`** with an image-reading tool. Check:
   - **Copy accuracy**: Every Chinese/English character, digit, and punctuation mark matches the brief with zero typos or duplicated words.
   - **Layout & legibility**: No unintended subject-over-text occlusion, strong contrast on small copy, clean margins.
   - **Craft**: Matches the card's tactile medium and trigger anchors; zero invented QR codes, watermarks, or fake UI buttons.
2. If any defect is found, diagnose the exact root cause in `prompts/poster.md`, fix it, and regenerate once (max 2 renders per poster by default).
3. Deliver the final clickable path to `poster/{topic-slug}/poster.png` and a brief summary (style card used, chosen variables, aspect, backend).

## Output Structure

```text
poster/{topic-slug}/
├── source-{slug}.md
├── prompts/poster.md
└── poster.png
```
