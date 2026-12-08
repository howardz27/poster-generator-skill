# Designer-Grade Poster Skill

**English** · [中文](README.zh.md)

- **Use online**: [https://www.summagraph.com/poster](https://www.summagraph.com/poster)
- **Live 32-Style E2E Benchmark (MiniMax H3 vs GPT-Image, 9:16)**: [English Comparison](https://howardz27.github.io/poster-generator-skill/en.html) · [中文对比页](https://howardz27.github.io/poster-generator-skill/)

A portable **Agent Skill** that turns any text into production-ready, designer-grade posters using a **Pure Text-Only + Gene-vs-Variable Separation** visual grammar architecture.

![32 poster styles rendered with GPT-Image arranged in a 4-row by 8-column grid](examples/poster-grid-en.jpg)

The input can be structured copy you've already organized or raw free-form text — the skill extracts the exact message hierarchy, selects one of **32 de-themed visual grammar cards**, designs fresh theme-specific visual variables (concept device, color palette, composition skeleton, decorative restraint), writes a precision prompt, renders the poster via any image-generation backend available to your agent, and performs visual QA.

---

## What's New (v2.0 Architecture Overhaul)

- **Pure Text-Only Paradigm (Zero Bundled Reference Images)**: Replaced legacy reference-image transfer with pure text visual grammar cards — eliminating third-party copyright rejections, template repetition, and aspect-ratio distortion.
- **Gene-vs-Variable Separation**: Replaced the old 20 styles + 15 static layout templates with **32 curated, de-themed Visual Grammar Cards** (`references/styles/*.md`). Each card uses a clean 3-section structure (**Locked Genes + Theme Variables + Trigger Anchors**) that locks only enduring medium/typography craft while letting the agent redesign the subject, palette, and composition fresh for every brief.
- **Cross-Model Generalization**: Verified end-to-end (`pi + DeepSeek v4.1 Flash`, 64/64 bilingual 9:16 benchmark) across both **GPT-Image** and **MiniMax H3** — [explore the side-by-side 4-column comparison](https://howardz27.github.io/poster-generator-skill/en.html).
- **Native Typography & Depth Discipline**: Enforces verbatim copy maps, zero invented QR codes/buttons/watermarks, clean surface-texture control (preventing unwanted creases/wrinkles), and unambiguous single-direction foreground-over-type layering.

---

## Architecture & Workflow

```mermaid
flowchart TD
    A["Raw User Brief / Text"] --> B["Step 1 · Content Extraction<br/>Headline, subhead, required facts, language & aspect ratio"]
    B --> C["Step 2 · Style Selection<br/>Pick 1 of 32 De-Themed Style Cards<br/>(references/style-index.md → styles/&lt;id&gt;.md)"]
    C --> D["Locked Style Genes<br/>Medium, tactile craft, typography skeleton,<br/>contrast rule &amp; de-themed trigger anchors"]
    C --> E["Open Theme Variables<br/>Redesign per brief (references/art-direction.md):<br/>1. Concept Device · 2. Theme Palette<br/>3. Composition Skeleton · 4. Restraint"]
    D --> F["Step 3 · Prompt Assembly<br/>(references/prompt-recipe.md)<br/>Genre + Scene/Craft + Verbatim Copy Map + Guardrail"]
    E --> F
    F --> G["Step 4 · Native Image Rendering<br/>Any agent image backend (GPT-Image / MiniMax H3 / Seedream)"]
    G --> H["Step 5 · Visual QA Inspection<br/>Check verbatim text, depth occlusion, texture &amp; bleed"]
    H -- "Defect found" --> F
    H -- "Pass" --> I["Final Production Poster (poster.png)"]
```

---

## Features

- **32 De-Themed Visual Grammar Styles** — covers commercial impact, modernist/editorial, tech/UI, Eastern ink/watercolor, routes/guides, and conceptual/tactile illustration.
- **Pure Text-Only & Model-Agnostic** — works seamlessly with **GPT-Image**, **MiniMax H3**, **Seedream**, or any image-generation tool exposed to your host agent.
- **Native Multi-Language Typography** — renders high-density Chinese, English, and bilingual copy accurately without post-hoc text overlay scripts.
- **Multi-Aspect Native Composition** — adapts composition naturally to `9:16`, `3:4`, `2:3`, `4:5`, `1:1`, and `16:9`.
- **Auditable Output Trail** — preserves `source-*.md -> prompts/poster.md -> poster.png` for easy review and iteration.

---

## Requirements

**The host agent must be able to call at least one image-generation capability** (e.g., GPT-Image, MiniMax H3, Seedream, or an image-generation skill/MCP tool).

---

## Use with Claude Code

### 1. Install

```bash
git clone https://github.com/howardz27/poster-generator-skill.git \
  ~/.claude/skills/poster-generator
```

Ensure Claude Code has access to an image-generation skill or tool, then restart Claude Code so the skill is discovered.

### 2. Invoke

```text
/poster-generator Make me a 9:16 vertical poster for this event, in English.
Dates: June 26–28, 2026
...
```

You can specify any **style ID** (32 options below), **aspect ratio** (`9:16`, `3:4`, `2:3`, `4:5`, `1:1`, `16:9`), and **language** in natural language. When unspecified, the skill recommends matching styles automatically.

---

## Use with Codex

### 1. Install

```bash
git clone https://github.com/howardz27/poster-generator-skill.git \
  ~/.agents/skills/poster-generator
```

### 2. Invoke

```text
$poster-generator Make a vertical 9:16 event poster from the following text, keep dates and venue accurate.
(paste content)
```

---

## Styles (32)

All previews below are **9:16 English end-to-end outputs rendered with GPT-Image** (`pi + DeepSeek v4.1 Flash + poster-generator skill`). Want to inspect the exact Query, Generated Prompt, and **MiniMax H3 vs GPT-Image** side-by-side? Visit the **[Live Comparison Page](https://howardz27.github.io/poster-generator-skill/en.html)**.

|  |  |  |  |
|:-:|:-:|:-:|:-:|
| <img src="examples/en/dark-brush-impact.jpg" width="180" alt="dark-brush-impact" /> | <img src="examples/en/doodle-sticker-board.jpg" width="180" alt="doodle-sticker-board" /> | <img src="examples/en/screenprint-silhouette.jpg" width="180" alt="screenprint-silhouette" /> | <img src="examples/en/pop-burst-commercial.jpg" width="180" alt="pop-burst-commercial" /> |
| `dark-brush-impact` | `doodle-sticker-board` | `screenprint-silhouette` | `pop-burst-commercial` |
| <img src="examples/en/retro-kraft-collage.jpg" width="180" alt="retro-kraft-collage" /> | <img src="examples/en/editorial-hero-photo.jpg" width="180" alt="editorial-hero-photo" /> | <img src="examples/en/quiet-window-luxury.jpg" width="180" alt="quiet-window-luxury" /> | <img src="examples/en/magazine-type-layer.jpg" width="180" alt="magazine-type-layer" /> |
| `retro-kraft-collage` | `editorial-hero-photo` | `quiet-window-luxury` | `magazine-type-layer` |
| <img src="examples/en/ink-wash-editorial.jpg" width="180" alt="ink-wash-editorial" /> | <img src="examples/en/narrative-scroll-paint.jpg" width="180" alt="narrative-scroll-paint" /> | <img src="examples/en/tactile-clay-diorama.jpg" width="180" alt="tactile-clay-diorama" /> | <img src="examples/en/gouache-storybook.jpg" width="180" alt="gouache-storybook" /> |
| `ink-wash-editorial` | `narrative-scroll-paint` | `tactile-clay-diorama` | `gouache-storybook` |
| <img src="examples/en/cinematic-contrast.jpg" width="180" alt="cinematic-contrast" /> | <img src="examples/en/surreal-macro-scale.jpg" width="180" alt="surreal-macro-scale" /> | <img src="examples/en/liquid-mineral-tech.jpg" width="180" alt="liquid-mineral-tech" /> | <img src="examples/en/object-map-route.jpg" width="180" alt="object-map-route" /> |
| `cinematic-contrast` | `surreal-macro-scale` | `liquid-mineral-tech` | `object-map-route` |
| <img src="examples/en/botanical-stamp-pun.jpg" width="180" alt="botanical-stamp-pun" /> | <img src="examples/en/polaroid-scrapbook.jpg" width="180" alt="polaroid-scrapbook" /> | <img src="examples/en/cutout-layer-reveal.jpg" width="180" alt="cutout-layer-reveal" /> | <img src="examples/en/envelope-card-suite.jpg" width="180" alt="envelope-card-suite" /> |
| `botanical-stamp-pun` | `polaroid-scrapbook` | `cutout-layer-reveal` | `envelope-card-suite` |
| <img src="examples/en/masked-letter-window.jpg" width="180" alt="masked-letter-window" /> | <img src="examples/en/torn-horizon-travel.jpg" width="180" alt="torn-horizon-travel" /> | <img src="examples/en/graphic-brutalism.jpg" width="180" alt="graphic-brutalism" /> | <img src="examples/en/risograph-zine.jpg" width="180" alt="risograph-zine" /> |
| `masked-letter-window` | `torn-horizon-travel` | `graphic-brutalism` | `risograph-zine` |
| <img src="examples/en/retro-futurism.jpg" width="180" alt="retro-futurism" /> | <img src="examples/en/glassmorphism-ui.jpg" width="180" alt="glassmorphism-ui" /> | <img src="examples/en/swiss-editorial.jpg" width="180" alt="swiss-editorial" /> | <img src="examples/en/luxury-editorial.jpg" width="180" alt="luxury-editorial" /> |
| `retro-futurism` | `glassmorphism-ui` | `swiss-editorial` | `luxury-editorial` |
| <img src="examples/en/japanese-ma-minimal.jpg" width="180" alt="japanese-ma-minimal" /> | <img src="examples/en/watercolor-field-notes.jpg" width="180" alt="watercolor-field-notes" /> | <img src="examples/en/inflatable-transparent-pop.jpg" width="180" alt="inflatable-transparent-pop" /> | <img src="examples/en/kinetic-action-type.jpg" width="180" alt="kinetic-action-type" /> |
| `japanese-ma-minimal` | `watercolor-field-notes` | `inflatable-transparent-pop` | `kinetic-action-type` |

> Scenario names and brand/event names in these examples are fictional illustrative skill outputs.

---

## Output Structure

```text
poster/{topic-slug}/
├── source-{slug}.md         # original input brief
├── prompts/poster.md        # final assembled pure-text prompt
└── poster.png               # rendered poster
```

Full workflow rules live in [`SKILL.md`](SKILL.md) and [`references/`](references/) (`style-index.md`, `art-direction.md`, `prompt-recipe.md`, and 32 `styles/*.md` cards).

---

## Contributing

Contributions are welcome: new de-themed visual grammar cards, prompt refinements, or benchmark cases.

1. Fork the repository, create a feature branch, and open a PR against `main`.
2. New styles must follow the 3-section grammar card structure under `references/styles/<id>.md` (**Locked Genes + Theme Variables + Trigger Anchors**) and be registered in `references/style-index.md`.
3. Keep reference files pure markdown and rendering-backend-agnostic.

---

## License

[MIT](LICENSE)
