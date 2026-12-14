# Designer-Grade Poster Skill

**English** · [中文](README.zh.md)

- **Use online**: [https://www.summagraph.com/poster](https://www.summagraph.com/poster)

A portable **Agent Skill** that turns any text into production-ready, designer-grade posters using a **Pure Text-Only + Gene-vs-Variable Separation** visual grammar architecture.

![32 poster styles rendered with GPT-Image arranged in a 4-row by 8-column grid](examples/poster-grid-en.jpg)

The input can be structured copy you've already organized or raw free-form text — the skill extracts the exact message hierarchy, selects one of **32 de-themed visual grammar cards**, designs fresh theme-specific visual variables (concept device, color palette, composition skeleton, decorative restraint), writes a precision prompt, renders the poster via any image-generation backend available to your agent, and performs visual QA.

---

## What's New (v2.1 Dual-Pipeline Reference Assets & EN Typography Upgrade)

- **Smart Dual-Pipeline Reference Image Support (Optional, Zero Impact on Pure Text-Only)**: Pure text-only generation remains the default with zero bundled reference images. When you attach your own images, the skill visually classifies and routes each asset via `references/reference-assets.md`:
  - **Channel A (Img2Img)**: Product photos, portraits, scenes, and style/layout references are routed to an image-to-image backend so the generated poster preserves subject identity while adopting the chosen visual grammar.
  - **Channel B (Exact-Pixel Overlay for QR Codes & Strict Logos)**: QR codes (including mini-program codes) and strict brand logos are **never** passed to the image-generation model. Instead, the prompt reserves a clean, style-matched mounting slot, and the built-in `scripts/composite_overlay.py` (Python + Pillow) composites the pixel-exact asset onto `poster_raw.png` with quiet-zone protection, auto-snap slot detection, optional background removal, and scannability verification.
- **Chinese Scene Engine + Western Typography Mapping (EN Posters)**: Uses a single source of truth of **32 de-themed Visual Grammar Cards** (`references/styles/*.md`) while mapping Eastern calligraphy/vertical-text genes onto idiomatic Western display letterforms (Trajan, Garamond, Didone, Druk, Helvetica Black, Poster Gothic) for `--lang en`, eliminating faux-brush Latin distortion and vertical-letter artifacts.
- **Pure Text-Only Paradigm & Gene-vs-Variable Separation (v2.0)**: 32 curated de-themed cards (**Locked Genes + Theme Variables + Trigger Anchors**) verified end-to-end across **MiniMax H3**, **GPT-Image**, **Seedream 5.0 Flash**, and **Seedream 5.5** (256/256 E2E) — [explore the interactive 4-model gallery](https://howardz27.github.io/poster-generator-skill/en.html).
- **Native Typography & Depth Discipline**: Enforces verbatim copy maps, raw prompt isolation (`prompts/poster.md`), zero invented QR codes/buttons/watermarks, exact pixel-aspect mapping, and clean foreground-over-type layering.

---

## Architecture & Workflow

![Poster Generator Skill Architecture & Workflow](examples/architecture-en.png)

> Editable draw.io source: [examples/architecture-en.drawio](examples/architecture-en.drawio) (compatible with [next-ai-draw-io](https://github.com/DayuanJiang/next-ai-draw-io) and draw.io)

---

## Features

- **32 De-Themed Visual Grammar Styles** — covers commercial impact, modernist/editorial, tech/UI, Eastern ink/watercolor, routes/guides, and conceptual/tactile illustration.
- **Pure Text-Only by Default + Dual-Pipeline Reference Assets** — zero bundled reference images; seamlessly supports user-supplied product photos, portraits, style refs (via img2img), and pixel-exact QR codes / brand logos (via slot reservation + built-in `scripts/composite_overlay.py`).
- **Model-Agnostic** — works with **GPT-Image**, **MiniMax H3**, **Seedream 5.0 Flash / 5.5**, or any image-generation tool exposed to your host agent.
- **Native Multi-Language Typography** — renders high-density Chinese, English (with built-in Western typography mapping), and bilingual copy accurately without post-hoc text overlay scripts.
- **Multi-Aspect Native Composition** — adapts composition naturally to `9:16`, `3:4`, `2:3`, `4:5`, `1:1`, `4:3`, `3:2`, and `16:9`.
- **Auditable Output Trail** — preserves `source-*.md -> prompts/poster.md -> poster.png` (plus `poster_raw.png` when QR/logo overlay is applied) for easy review and iteration.

---

## Requirements

- **The host agent must be able to call at least one image-generation capability** (e.g., GPT-Image, MiniMax H3, Seedream, or an image-generation skill/MCP tool).
- **Optional (only for Channel B QR code / strict logo compositing)**: Python 3 with `Pillow` (`pip install pillow`) for `scripts/composite_overlay.py` (optional `opencv-python` for automatic QR decode verification).

---

## Installation & Usage

### Option 1: One-Command Install (Recommended)

Works across **Antigravity**, **Claude Code**, **Codex**, **Cursor**, **OpenCode**, and other Agent Skills-compatible clients:

```bash
npx skills add howardz27/poster-generator-skill
```

### Option 2: Manual `git clone` by Agent

| Agent | Global Install Path | Project-Scoped Path |
|---|---|---|
| **Antigravity** | `~/.gemini/config/skills/poster-generator` (or `~/.agents/skills/poster-generator`) | `.agents/skills/poster-generator` |
| **Claude Code** | `~/.claude/skills/poster-generator` | `.claude/skills/poster-generator` |
| **Codex** | `~/.agents/skills/poster-generator` | `.agents/skills/poster-generator` |
| **Pi / Others** | `~/.agents/skills/poster-generator` (or pass `--skill <path>`) | `.agents/skills/poster-generator` |

<details>
<summary>Show manual clone commands</summary>

**Antigravity** (built-in image generation works out of the box):
```bash
git clone https://github.com/howardz27/poster-generator-skill.git \
  ~/.gemini/config/skills/poster-generator
```

**Claude Code** (requires an image-generation skill/MCP tool; restart after install):
```bash
git clone https://github.com/howardz27/poster-generator-skill.git \
  ~/.claude/skills/poster-generator
```

**Codex / Universal `.agents` directory**:
```bash
git clone https://github.com/howardz27/poster-generator-skill.git \
  ~/.agents/skills/poster-generator
```

</details>

### How to Invoke

Just describe your poster in natural language (or trigger explicitly with `/poster-generator` in Claude Code / `$poster-generator` in Codex):

```text
Make me a 9:16 vertical poster for this event in English (style: swiss-editorial).
Title: Design Systems Summit 2026
Dates: June 26–28, 2026 · San Francisco
...
```

- **Optional parameters**: specify any **style ID** (32 options below), **aspect ratio** (`9:16`, `3:4`, `2:3`, `4:5`, `1:1`, `4:3`, `3:2`, `16:9`), **language**, **image backend**, or attach **reference images** (`--ref` or file paths in natural language — e.g., product photo + event QR code + brand logo).
- When unspecified, the skill automatically recommends the best-fitting styles based on your copy density, subject, and tone.

---

## Reference Image Support (Dual-Pipeline)

Pure text-only generation remains the default with zero bundled templates. When you attach your own images in natural language (or via `--ref`), the skill visually classifies each asset and routes it automatically (`references/reference-assets.md`):

- **Channel A — Img2Img (`product`, `portrait`, `scene`, `style_layout`)**: Passed to an img2img-capable backend so the poster adopts the chosen visual grammar while keeping product form (90–100% intact per the Bleed Boundary rule) or portrait likeness faithful.
- **Channel B — Slot Reservation + Pixel-Exact Overlay (`qr_code`, `strict_logo`)**: Never fed to the image-generation model. The prompt reserves a clean, style-matched slot, and the built-in [`scripts/composite_overlay.py`](scripts/composite_overlay.py) composites the pixel-exact QR code or brand logo onto `poster_raw.png` with quiet-zone protection and scannability verification.

### 3 Reference-Image Showcase Examples (`pi + DeepSeek v4.1 Flash + GPT-Image`)

All QR codes below are real, pixel-exact overlays that scan directly to `https://www.summagraph.com`.

| Scenario & Input Assets | English Output (9:16) | Chinese Output (9:16) |
|---|:-:|:-:|
| **1. Product Photo (Img2Img) + Scannable QR Code (Overlay)**<br />Style: `editorial-hero-photo`<br /><br /><img src="examples/ref-cases/assets/coffee_tin.jpg" width="110" alt="Product photo" /> <img src="examples/ref-cases/assets/qr-summagraph.png" width="110" alt="summagraph.com QR code" /><br /><sub>Channel A preserves the full tin silhouette & label; Channel B reserves a dark footer card and composites the pixel-exact QR code.</sub> | <img src="examples/ref-cases/case1-product-qr-en.jpg" width="200" alt="Product + QR EN" /> | <img src="examples/ref-cases/case1-product-qr-zh.jpg" width="200" alt="Product + QR ZH" /> |
| **2. Pure Text Base + Strict Brand Logo + Scannable QR Code (Dual Overlay)**<br />Style: `swiss-editorial`<br /><br /><img src="examples/ref-cases/assets/logo_atelier_dark.png" width="140" alt="Brand logo" /><br /><img src="examples/ref-cases/assets/qr-summagraph.png" width="110" alt="summagraph.com QR code" /><br /><sub>Pure text-only base render (no img2img needed); Channel B composites both the crisp brand logo (top-left) and QR code (bottom-right).</sub> | <img src="examples/ref-cases/case2-logo-qr-pure-en.jpg" width="200" alt="Logo + QR EN" /> | <img src="examples/ref-cases/case2-logo-qr-pure-zh.jpg" width="200" alt="Logo + QR ZH" /> |
| **3. Portrait Photo (Img2Img) + Strict Brand Logo (Overlay)**<br />Style: `magazine-type-layer`<br /><br /><img src="examples/ref-cases/assets/speaker_portrait.jpg" width="110" alt="Speaker portrait" /><br /><img src="examples/ref-cases/assets/logo_atelier_dark.png" width="140" alt="Brand logo" /><br /><sub>Channel A preserves speaker likeness while interlocking with oversized magazine display type; Channel B composites the organizer logo pixel-exact.</sub> | <img src="examples/ref-cases/case3-portrait-logo-en.jpg" width="200" alt="Portrait + Logo EN" /> | <img src="examples/ref-cases/case3-portrait-logo-zh.jpg" width="200" alt="Portrait + Logo ZH" /> |

---

## Styles (32)

All previews below are **9:16 English end-to-end outputs rendered with GPT-Image** (`pi + DeepSeek v4.1 Flash + poster-generator skill`). Want to compare **MiniMax H3, GPT-Image, Seedream 5.0 Flash, and Seedream 5.5** side-by-side and inspect every generated prompt? Visit the **[Live 4-Model Gallery](https://howardz27.github.io/poster-generator-skill/en.html)**.

|  |  |  |  |
|:-:|:-:|:-:|:-:|
| <img src="examples/en/kinetic-action-type.jpg" width="180" alt="kinetic-action-type" /> | <img src="examples/en/inflatable-transparent-pop.jpg" width="180" alt="inflatable-transparent-pop" /> | <img src="examples/en/watercolor-field-notes.jpg" width="180" alt="watercolor-field-notes" /> | <img src="examples/en/japanese-ma-minimal.jpg" width="180" alt="japanese-ma-minimal" /> |
| `kinetic-action-type` | `inflatable-transparent-pop` | `watercolor-field-notes` | `japanese-ma-minimal` |
| <img src="examples/en/luxury-editorial.jpg" width="180" alt="luxury-editorial" /> | <img src="examples/en/swiss-editorial.jpg" width="180" alt="swiss-editorial" /> | <img src="examples/en/glassmorphism-ui.jpg" width="180" alt="glassmorphism-ui" /> | <img src="examples/en/retro-futurism.jpg" width="180" alt="retro-futurism" /> |
| `luxury-editorial` | `swiss-editorial` | `glassmorphism-ui` | `retro-futurism` |
| <img src="examples/en/risograph-zine.jpg" width="180" alt="risograph-zine" /> | <img src="examples/en/graphic-brutalism.jpg" width="180" alt="graphic-brutalism" /> | <img src="examples/en/torn-horizon-travel.jpg" width="180" alt="torn-horizon-travel" /> | <img src="examples/en/masked-letter-window.jpg" width="180" alt="masked-letter-window" /> |
| `risograph-zine` | `graphic-brutalism` | `torn-horizon-travel` | `masked-letter-window` |
| <img src="examples/en/envelope-card-suite.jpg" width="180" alt="envelope-card-suite" /> | <img src="examples/en/cutout-layer-reveal.jpg" width="180" alt="cutout-layer-reveal" /> | <img src="examples/en/polaroid-scrapbook.jpg" width="180" alt="polaroid-scrapbook" /> | <img src="examples/en/botanical-stamp-pun.jpg" width="180" alt="botanical-stamp-pun" /> |
| `envelope-card-suite` | `cutout-layer-reveal` | `polaroid-scrapbook` | `botanical-stamp-pun` |
| <img src="examples/en/object-map-route.jpg" width="180" alt="object-map-route" /> | <img src="examples/en/liquid-mineral-tech.jpg" width="180" alt="liquid-mineral-tech" /> | <img src="examples/en/surreal-macro-scale.jpg" width="180" alt="surreal-macro-scale" /> | <img src="examples/en/cinematic-contrast.jpg" width="180" alt="cinematic-contrast" /> |
| `object-map-route` | `liquid-mineral-tech` | `surreal-macro-scale` | `cinematic-contrast` |
| <img src="examples/en/gouache-storybook.jpg" width="180" alt="gouache-storybook" /> | <img src="examples/en/tactile-clay-diorama.jpg" width="180" alt="tactile-clay-diorama" /> | <img src="examples/en/narrative-scroll-paint.jpg" width="180" alt="narrative-scroll-paint" /> | <img src="examples/en/ink-wash-editorial.jpg" width="180" alt="ink-wash-editorial" /> |
| `gouache-storybook` | `tactile-clay-diorama` | `narrative-scroll-paint` | `ink-wash-editorial` |
| <img src="examples/en/magazine-type-layer.jpg" width="180" alt="magazine-type-layer" /> | <img src="examples/en/quiet-window-luxury.jpg" width="180" alt="quiet-window-luxury" /> | <img src="examples/en/editorial-hero-photo.jpg" width="180" alt="editorial-hero-photo" /> | <img src="examples/en/retro-kraft-collage.jpg" width="180" alt="retro-kraft-collage" /> |
| `magazine-type-layer` | `quiet-window-luxury` | `editorial-hero-photo` | `retro-kraft-collage` |
| <img src="examples/en/pop-burst-commercial.jpg" width="180" alt="pop-burst-commercial" /> | <img src="examples/en/screenprint-silhouette.jpg" width="180" alt="screenprint-silhouette" /> | <img src="examples/en/doodle-sticker-board.jpg" width="180" alt="doodle-sticker-board" /> | <img src="examples/en/dark-brush-impact.jpg" width="180" alt="dark-brush-impact" /> |
| `pop-burst-commercial` | `screenprint-silhouette` | `doodle-sticker-board` | `dark-brush-impact` |

> Scenario names and brand/event names in these examples are fictional illustrative skill outputs.

---

## Output Structure

```text
poster/{topic-slug}/
├── source-{slug}.md         # original input brief
├── prompts/poster.md        # final assembled raw image-generation prompt
├── poster_raw.png           # base render before QR/logo overlay (Channel B only)
└── poster.png               # final rendered poster
```

Full workflow rules live in [`SKILL.md`](SKILL.md), [`references/`](references/) (`style-index.md`, `art-direction.md`, `prompt-recipe.md`, `reference-assets.md`, and 32 `styles/*.md` cards), and [`scripts/composite_overlay.py`](scripts/composite_overlay.py).

---

## Built by SummaGraph · Related Visual AI Tools

This open-source skill powers the online Poster Generator inside **[SummaGraph](https://www.summagraph.com/)** — an AI visual workspace for posters and structured infographics:

- **[Online AI Poster Generator](https://www.summagraph.com/poster)** — Run all 32 visual grammar styles directly in the browser with no CLI setup.
- **[Editable AI Infographic Studio](https://www.summagraph.com/editable-ai-infographic-generator)** — Turn articles and reports into layered HTML/CSS infographics with native PNG, PDF & SVG export ([try the no-login live SVG sandbox](https://www.summagraph.com/editable-ai-infographic-generator#try-editor)).
- **[8 Best AI Infographic Generators (Same-Article Benchmark)](https://www.summagraph.com/best-ai-infographic-generators)** — Side-by-side raw outputs testing 8 leading tools on the exact same 940-word article.
- **[SummaGraph Agent Skills & API](https://www.summagraph.com/agents)** — Connect Claude Code, Codex, and Antigravity to SummaGraph's visual generation endpoints.

---

## Contributing

Contributions are welcome: new de-themed visual grammar cards, prompt refinements, or benchmark cases.

1. Fork the repository, create a feature branch, and open a PR against `main`.
2. New styles must follow the 3-section grammar card structure under `references/styles/<id>.md` (**Locked Genes + Theme Variables + Trigger Anchors**) and be registered in `references/style-index.md`.
3. Keep reference files pure markdown and rendering-backend-agnostic.

---

## License

[MIT](LICENSE)
