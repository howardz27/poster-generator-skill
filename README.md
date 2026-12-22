# Designer-Grade Poster Skill

**English** · [中文](README.zh.md) · [Try it online](https://www.summagraph.com/poster) · [Get started](#installation-and-usage)

Turn an event announcement, a product brief or a few rough notes into a poster. Choose from **30 general styles** and **44 holiday styles**, each fine-tuned for use across image models.

![30 English poster designs rendered with GPT-Image, arranged in three rows](examples/poster-grid-en.jpg)

- **Choose a look.** Pick a style from the gallery, ask for 3–4 recommendations tailored to your brief or let the agent choose.
- **Design for different screens.** Make a vertical announcement for phones, a square post for social media or a widescreen backdrop. Specify the language and the exact title, date, venue and sign-up details.
- **Use your own assets.** Combine a product photo, portrait or setting with your original logo and a scannable QR code.
- **Keep what you need for revisions.** The agent saves your brief and image prompt alongside the poster so you can change the copy, try another style or compare versions.

<a id="general-styles"></a>

## General poster styles (30)

Try bold type and action photography for a race, soft daylight and open space for a tea launch, or a miniature clay scene for a family workshop. The palette and layout adapt to the subject, amount of text and format.

The gallery above shows English posters made with **GPT-Image**. [See the same styles in Chinese with MiniMax H3 Image](README.zh.md#general-styles) or [compare both models with Seedream 5.0 Flash and Seedream 5.5](https://howardz27.github.io/poster-generator-skill/en.html).

<details>
<summary>Browse all 30 English posters and their style IDs</summary>

|  |  |  |  |  |
|:-:|:-:|:-:|:-:|:-:|
| <img src="examples/en/kinetic-action-type.jpg" width="160" alt="kinetic-action-type" /> | <img src="examples/en/inflatable-transparent-pop.jpg" width="160" alt="inflatable-transparent-pop" /> | <img src="examples/en/watercolor-field-notes.jpg" width="160" alt="watercolor-field-notes" /> | <img src="examples/en/japanese-ma-minimal.jpg" width="160" alt="japanese-ma-minimal" /> | <img src="examples/en/luxury-editorial.jpg" width="160" alt="luxury-editorial" /> |
| `kinetic-action-type` | `inflatable-transparent-pop` | `watercolor-field-notes` | `japanese-ma-minimal` | `luxury-editorial` |
| <img src="examples/en/glassmorphism-ui.jpg" width="160" alt="glassmorphism-ui" /> | <img src="examples/en/retro-futurism.jpg" width="160" alt="retro-futurism" /> | <img src="examples/en/risograph-zine.jpg" width="160" alt="risograph-zine" /> | <img src="examples/en/graphic-brutalism.jpg" width="160" alt="graphic-brutalism" /> | <img src="examples/en/torn-horizon-travel.jpg" width="160" alt="torn-horizon-travel" /> |
| `glassmorphism-ui` | `retro-futurism` | `risograph-zine` | `graphic-brutalism` | `torn-horizon-travel` |
| <img src="examples/en/masked-letter-window.jpg" width="160" alt="masked-letter-window" /> | <img src="examples/en/envelope-card-suite.jpg" width="160" alt="envelope-card-suite" /> | <img src="examples/en/cutout-layer-reveal.jpg" width="160" alt="cutout-layer-reveal" /> | <img src="examples/en/botanical-stamp-pun.jpg" width="160" alt="botanical-stamp-pun" /> | <img src="examples/en/object-map-route.jpg" width="160" alt="object-map-route" /> |
| `masked-letter-window` | `envelope-card-suite` | `cutout-layer-reveal` | `botanical-stamp-pun` | `object-map-route` |
| <img src="examples/en/liquid-mineral-tech.jpg" width="160" alt="liquid-mineral-tech" /> | <img src="examples/en/surreal-macro-scale.jpg" width="160" alt="surreal-macro-scale" /> | <img src="examples/en/cinematic-contrast.jpg" width="160" alt="cinematic-contrast" /> | <img src="examples/en/gouache-storybook.jpg" width="160" alt="gouache-storybook" /> | <img src="examples/en/tactile-clay-diorama.jpg" width="160" alt="tactile-clay-diorama" /> |
| `liquid-mineral-tech` | `surreal-macro-scale` | `cinematic-contrast` | `gouache-storybook` | `tactile-clay-diorama` |
| <img src="examples/en/narrative-scroll-paint.jpg" width="160" alt="narrative-scroll-paint" /> | <img src="examples/en/ink-wash-editorial.jpg" width="160" alt="ink-wash-editorial" /> | <img src="examples/en/magazine-type-layer.jpg" width="160" alt="magazine-type-layer" /> | <img src="examples/en/quiet-window-luxury.jpg" width="160" alt="quiet-window-luxury" /> | <img src="examples/en/editorial-hero-photo.jpg" width="160" alt="editorial-hero-photo" /> |
| `narrative-scroll-paint` | `ink-wash-editorial` | `magazine-type-layer` | `quiet-window-luxury` | `editorial-hero-photo` |
| <img src="examples/en/retro-kraft-collage.jpg" width="160" alt="retro-kraft-collage" /> | <img src="examples/en/pop-burst-commercial.jpg" width="160" alt="pop-burst-commercial" /> | <img src="examples/en/screenprint-silhouette.jpg" width="160" alt="screenprint-silhouette" /> | <img src="examples/en/doodle-sticker-board.jpg" width="160" alt="doodle-sticker-board" /> | <img src="examples/en/dark-brush-impact.jpg" width="160" alt="dark-brush-impact" /> |
| `retro-kraft-collage` | `pop-burst-commercial` | `screenprint-silhouette` | `doodle-sticker-board` | `dark-brush-impact` |

</details>

## Holiday poster styles (44)

Describe a Christmas market, a New Year’s Eve concert, a Lunar New Year dinner or a Valentine’s Day screening to get style suggestions for that occasion. Open a sheet to see the Chinese H3 Image posters and their style IDs. [View selected English posters made with GPT-Image](examples/festival-sampler-en.jpg).

|  |  |
|:--:|:--:|
| <a href="examples/festivals/christmas.jpg"><img src="examples/festivals/christmas.jpg" width="222" alt="10 Christmas poster styles" /></a><br />**Christmas** (10) | <a href="examples/festivals/new-year.jpg"><img src="examples/festivals/new-year.jpg" width="222" alt="10 New Year poster styles" /></a><br />**New Year** (10) |
| <a href="examples/festivals/spring-festival.jpg"><img src="examples/festivals/spring-festival.jpg" width="310" alt="14 Spring Festival poster styles" /></a><br />**Spring Festival** (14) | <a href="examples/festivals/valentine.jpg"><img src="examples/festivals/valentine.jpg" width="222" alt="10 Valentine’s Day poster styles" /></a><br />**Valentine’s Day** (10) |

### New Year dates and zodiac artwork

Leave the year open and the skill uses the local date to choose the year to celebrate and the zodiac animal for Lunar New Year. A countdown poster can show December 31 as the event date while welcoming the next year in the headline. You can also choose an animal yourself or leave the year off the poster.

These four briefs specified neither the year nor the animal. The skill selected **2027, the Year of the Goat**, and adapted the motif for a folk greeting card, a lantern fair, a family gift and a premium gift box.

![Four English Year of the Goat posters rendered with GPT-Image in paper cutting, lantern craft, painted clay and gold foil](examples/festivals/spring-zodiac-en.jpg)

[Paper cutting](examples/festivals/zodiac/en/cny-zodiac-cutpaper.jpg) · [Lantern craft](examples/festivals/zodiac/en/cny-zodiac-lantern.jpg) · [Painted clay](examples/festivals/zodiac/en/cny-zodiac-clay.jpg) · [Gold foil](examples/festivals/zodiac/en/cny-zodiac-foil.jpg) · [Compare Chinese posters](examples/festivals/spring-zodiac.jpg)

## Photos, logos and QR codes

Attach your files and describe what to keep and where to place it. For example, “Use this photo of the coffee tin for a launch poster. Put the tasting reservation QR code in the bottom right.” The QR codes in the first two examples link to [SummaGraph](https://www.summagraph.com/). Open the posters at full size to scan them.

| Brief and input assets | English · GPT-Image | Chinese · H3 Image |
|---|:-:|:-:|
| **Coffee launch · Product photo and QR code**<br /><br /><img src="examples/ref-cases/assets/coffee_tin.jpg" width="110" alt="Product photo" /> <img src="examples/ref-cases/assets/qr-summagraph.png" width="110" alt="summagraph.com QR code" /> | <img src="examples/ref-cases/case1-product-qr-en.jpg" width="200" alt="Product + QR EN" /> | <img src="examples/ref-cases/case1-product-qr-zh.jpg" width="200" alt="Product + QR ZH" /> |
| **Design exhibition · Logo and QR code**<br /><br /><img src="examples/ref-cases/assets/logo_atelier_dark.png" width="140" alt="Brand logo" /><br /><img src="examples/ref-cases/assets/qr-summagraph.png" width="110" alt="summagraph.com QR code" /> | <img src="examples/ref-cases/case2-logo-qr-pure-en.jpg" width="200" alt="Logo + QR EN" /> | <img src="examples/ref-cases/case2-logo-qr-pure-zh.jpg" width="200" alt="Logo + QR ZH" /> |
| **Architecture talk · Portrait and logo**<br /><br /><img src="examples/ref-cases/assets/speaker_portrait.jpg" width="110" alt="Speaker portrait" /><br /><img src="examples/ref-cases/assets/logo_atelier_dark.png" width="140" alt="Brand logo" /> | <img src="examples/ref-cases/case3-portrait-logo-en.jpg" width="200" alt="Portrait + Logo EN" /> | <img src="examples/ref-cases/case3-portrait-logo-zh.jpg" width="200" alt="Portrait + Logo ZH" /> |

Before publishing, check the likeness, product labels and printed text. Scan the QR code on the final export to verify its destination.

## Installation and usage

Use an agent that can load skills and view images, and connect an image generator. You can also save the prompt and render the poster in another tool.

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

### Quick start

Send this brief to your agent after installation. You can also invoke the skill with `/poster-generator` in Claude Code or `$poster-generator` in Codex.

```text
Make a 9:16 product launch poster in English. Use glassmorphism-ui.
Top label "2026 DEVELOPER PREVIEW"
Headline "LUMEN 2.0"
Subhead "INTERFACES LIGHT AS AIR"
Description "ADAPTIVE SPATIAL GLASS ENGINE · FLUID MOTION"
Features "LIVE OPTICAL REFRACTION / CROSS-DEVICE SYNC / TIMELINE MOTION"
Footer "PUBLIC BETA JUNE 10 · LUMENOFFICIAL.DEV"
```

[See the English poster](examples/en/glassmorphism-ui.jpg) · [See the Chinese version](examples/zh/glassmorphism-ui.jpg)

To let the agent choose the style, replace the first line with “Make a 9:16 product launch poster in English. Pick a style for me.”

<details>
<summary>More examples and optional settings</summary>

```text
Make me a 9:16 vertical poster for this event in English (style: luxury-editorial).
Title: Design Systems Summit 2026
Dates: June 26–28, 2026 · San Francisco
...
```

| Option | Behavior |
|---|---|
| `--style` | Choose a general or holiday style ID. |
| `--festival` | Select `christmas`, `new-year`, `spring-festival` or `valentine`. |
| `--aspect` | Defaults to `3:4`. Also accepts `9:16`, `2:3`, `4:5`, `1:1` and `16:9`. The tool may use its closest available size. |
| `--lang` | Defaults to the language of your brief. Use `en`, `zh` or another target language. |
| `--backend` | Name an image tool or model available to your agent. The sample models are optional. |
| `--ref` | Supply image paths or attach the files directly. |

</details>

<details>
<summary>Requirements for reference photos, logos and QR codes</summary>

Product, portrait, scene and layout references require an image tool that accepts images. For original logos and QR codes, use Python 3.8+ and Pillow. Optional `opencv-python` enables automatic QR decoding.

```bash
python3 -m pip install "Pillow>=9.1"
```

</details>

## How it works

![Six steps from the original brief through style selection, art direction, prompt writing, rendering and visual review](examples/architecture-en.png)

- **Style and composition.** A style defines the medium, lettering and contrast. The layout responds to the brief. For instance, in the frosted glass style, the information panels face forward while light bends behind them.
- **Copy and assets.** The agent separates design instructions from the words to print and assigns space to headlines, features and event details. Photos guide the image, while original logos and QR codes go into reserved spaces.
- **Visual review.** The agent checks the subject and headline at thumbnail size, then inspects the same image at full size for text and asset details. The thumbnail requires no extra render. When a new render is needed, the agent revises the prompt and retries once by default.

## More from SummaGraph

[Online poster generator](https://www.summagraph.com/poster) · [Editable infographic studio](https://www.summagraph.com/editable-ai-infographic-generator) · [Infographic tool comparison](https://www.summagraph.com/best-ai-infographic-generators) · [Agent skills and API](https://www.summagraph.com/agents)

[Give feedback or suggest a style](https://github.com/howardz27/poster-generator-skill/issues) · [MIT license](LICENSE)
