# Designer-Grade Poster Skill

**English** · [中文](README.zh.md) · [Try it online](https://www.summagraph.com/poster) · [Install](#installation)

Turn an event notice, product brief or rough notes into a poster. The `poster-generator` skill works with your agent’s image tools and includes **30 general styles** and **44 holiday styles**. It saves the brief, the image prompt and the finished poster so you can revise any of them.

![30 English poster designs rendered with GPT-Image, arranged in three rows](examples/poster-grid-en.jpg)

## Quick start

After installation, describe the poster in a message to your agent. Give it the exact words you want printed.

```text
Make a 9:16 product launch poster in English. Use glassmorphism-ui.
Headline "LUMEN 2.0"
Subhead "INTERFACES LIGHT AS AIR"
Features "LIVE OPTICAL REFRACTION / CROSS-DEVICE SYNC / TIMELINE MOTION"
Footer "PUBLIC BETA JUNE 10 · LUMENOFFICIAL.DEV"
```

Leave the style open for a shortlist of 3–4 options, or ask the agent to pick one. It considers the subject, amount of copy, mood and format. If it needs a choice of style or image tool, it asks about both together.

## How it works

![Six steps from the original brief through style selection, art direction, prompt writing, rendering and visual review](examples/architecture-en.png)

- **Style and layout.** Each [style card](references/style-index.md) defines the medium, lettering and contrast. The agent chooses a visual idea, palette, composition and level of detail for each brief. For example, in `glassmorphism-ui` the panels face forward while light bends behind the frosted glass.
- **Copy.** The agent separates instructions from visible text, preserves the supplied wording and assigns each line a place on the poster. The prompt can describe the scene in Chinese while keeping the printed copy in English.
- **Review.** The agent checks the headline and subject at thumbnail size, then inspects text, materials and any supplied assets at full size. These are two views of the same image. If a problem needs a new render, the agent revises the prompt and retries once by default. Placement fixes for logos and QR codes only require another overlay pass.

[Workflow instructions](SKILL.md) · [Art direction](references/art-direction.md) · [Prompt format](references/prompt-recipe.md) · [Editable diagram](examples/architecture-en.drawio)

<a id="general-styles"></a>

## General styles (30)

Pi Agent and DeepSeek V4.1 Flash prepared the prompts for the 30 English examples below. **GPT-Image** rendered them with a 9:16 target. The [Chinese gallery](README.zh.md#general-styles) shows the same styles rendered with **MiniMax H3 Image**. Click a style ID to read its design rules.

|  |  |  |  |  |
|:-:|:-:|:-:|:-:|:-:|
| <img src="examples/en/kinetic-action-type.jpg" width="160" alt="kinetic-action-type" /> | <img src="examples/en/inflatable-transparent-pop.jpg" width="160" alt="inflatable-transparent-pop" /> | <img src="examples/en/watercolor-field-notes.jpg" width="160" alt="watercolor-field-notes" /> | <img src="examples/en/japanese-ma-minimal.jpg" width="160" alt="japanese-ma-minimal" /> | <img src="examples/en/luxury-editorial.jpg" width="160" alt="luxury-editorial" /> |
| [`kinetic-action-type`](references/styles/kinetic-action-type.md) | [`inflatable-transparent-pop`](references/styles/inflatable-transparent-pop.md) | [`watercolor-field-notes`](references/styles/watercolor-field-notes.md) | [`japanese-ma-minimal`](references/styles/japanese-ma-minimal.md) | [`luxury-editorial`](references/styles/luxury-editorial.md) |
| <img src="examples/en/glassmorphism-ui.jpg" width="160" alt="glassmorphism-ui" /> | <img src="examples/en/retro-futurism.jpg" width="160" alt="retro-futurism" /> | <img src="examples/en/risograph-zine.jpg" width="160" alt="risograph-zine" /> | <img src="examples/en/graphic-brutalism.jpg" width="160" alt="graphic-brutalism" /> | <img src="examples/en/torn-horizon-travel.jpg" width="160" alt="torn-horizon-travel" /> |
| [`glassmorphism-ui`](references/styles/glassmorphism-ui.md) | [`retro-futurism`](references/styles/retro-futurism.md) | [`risograph-zine`](references/styles/risograph-zine.md) | [`graphic-brutalism`](references/styles/graphic-brutalism.md) | [`torn-horizon-travel`](references/styles/torn-horizon-travel.md) |
| <img src="examples/en/masked-letter-window.jpg" width="160" alt="masked-letter-window" /> | <img src="examples/en/envelope-card-suite.jpg" width="160" alt="envelope-card-suite" /> | <img src="examples/en/cutout-layer-reveal.jpg" width="160" alt="cutout-layer-reveal" /> | <img src="examples/en/botanical-stamp-pun.jpg" width="160" alt="botanical-stamp-pun" /> | <img src="examples/en/object-map-route.jpg" width="160" alt="object-map-route" /> |
| [`masked-letter-window`](references/styles/masked-letter-window.md) | [`envelope-card-suite`](references/styles/envelope-card-suite.md) | [`cutout-layer-reveal`](references/styles/cutout-layer-reveal.md) | [`botanical-stamp-pun`](references/styles/botanical-stamp-pun.md) | [`object-map-route`](references/styles/object-map-route.md) |
| <img src="examples/en/liquid-mineral-tech.jpg" width="160" alt="liquid-mineral-tech" /> | <img src="examples/en/surreal-macro-scale.jpg" width="160" alt="surreal-macro-scale" /> | <img src="examples/en/cinematic-contrast.jpg" width="160" alt="cinematic-contrast" /> | <img src="examples/en/gouache-storybook.jpg" width="160" alt="gouache-storybook" /> | <img src="examples/en/tactile-clay-diorama.jpg" width="160" alt="tactile-clay-diorama" /> |
| [`liquid-mineral-tech`](references/styles/liquid-mineral-tech.md) | [`surreal-macro-scale`](references/styles/surreal-macro-scale.md) | [`cinematic-contrast`](references/styles/cinematic-contrast.md) | [`gouache-storybook`](references/styles/gouache-storybook.md) | [`tactile-clay-diorama`](references/styles/tactile-clay-diorama.md) |
| <img src="examples/en/narrative-scroll-paint.jpg" width="160" alt="narrative-scroll-paint" /> | <img src="examples/en/ink-wash-editorial.jpg" width="160" alt="ink-wash-editorial" /> | <img src="examples/en/magazine-type-layer.jpg" width="160" alt="magazine-type-layer" /> | <img src="examples/en/quiet-window-luxury.jpg" width="160" alt="quiet-window-luxury" /> | <img src="examples/en/editorial-hero-photo.jpg" width="160" alt="editorial-hero-photo" /> |
| [`narrative-scroll-paint`](references/styles/narrative-scroll-paint.md) | [`ink-wash-editorial`](references/styles/ink-wash-editorial.md) | [`magazine-type-layer`](references/styles/magazine-type-layer.md) | [`quiet-window-luxury`](references/styles/quiet-window-luxury.md) | [`editorial-hero-photo`](references/styles/editorial-hero-photo.md) |
| <img src="examples/en/retro-kraft-collage.jpg" width="160" alt="retro-kraft-collage" /> | <img src="examples/en/pop-burst-commercial.jpg" width="160" alt="pop-burst-commercial" /> | <img src="examples/en/screenprint-silhouette.jpg" width="160" alt="screenprint-silhouette" /> | <img src="examples/en/doodle-sticker-board.jpg" width="160" alt="doodle-sticker-board" /> | <img src="examples/en/dark-brush-impact.jpg" width="160" alt="dark-brush-impact" /> |
| [`retro-kraft-collage`](references/styles/retro-kraft-collage.md) | [`pop-burst-commercial`](references/styles/pop-burst-commercial.md) | [`screenprint-silhouette`](references/styles/screenprint-silhouette.md) | [`doodle-sticker-board`](references/styles/doodle-sticker-board.md) | [`dark-brush-impact`](references/styles/dark-brush-impact.md) |

These examples use illustrative briefs. Check names, dates, prices and small print before publishing. The [four-model gallery](https://howardz27.github.io/poster-generator-skill/en.html) compares outputs from H3 Image, GPT-Image, Seedream 5.0 Flash and Seedream 5.5.

## Holiday poster styles (44)

Select a sheet to see all style IDs or a holiday name to open its guide. The sheets show Chinese H3 Image posters. [View English GPT-Image examples](examples/festival-sampler-en.jpg).

|  |  |
|:--:|:--:|
| <a href="examples/festivals/christmas.jpg"><img src="examples/festivals/christmas.jpg" width="222" alt="10 Christmas poster styles" /></a><br />[**Christmas**](references/festivals/christmas.md) (10) | <a href="examples/festivals/new-year.jpg"><img src="examples/festivals/new-year.jpg" width="222" alt="10 New Year poster styles" /></a><br />[**New Year**](references/festivals/new-year.md) (10) |
| <a href="examples/festivals/spring-festival.jpg"><img src="examples/festivals/spring-festival.jpg" width="310" alt="14 Spring Festival poster styles" /></a><br />[**Spring Festival**](references/festivals/spring-festival.md) (14) | <a href="examples/festivals/valentine.jpg"><img src="examples/festivals/valentine.jpg" width="222" alt="10 Valentine’s Day poster styles" /></a><br />[**Valentine’s Day**](references/festivals/valentine.md) (10) |

```text
Make a Christmas market poster. Pick the style automatically. Print "WINTER MARKET".
--festival new-year --style ny-firework-city --aspect 9:16 "NEW YEAR CONCERT"
--festival spring-festival --style cny-scroll-lantern "LANTERN RIVER"
--style val-cinema-still "Valentine’s Rooftop Cinema"
```

An explicit style ID takes precedence. Otherwise the holiday theme selects a pack. Lunar New Year and reunion dinners use Spring Festival. A December 31 countdown uses New Year. A date alone, a music festival or another holiday stays in the general library. You can also ask for the [holiday catalog](references/festivals/index.md) without generating an image.

### New Year dates and Chinese zodiac artwork

When you leave out the year, the agent checks the local date. For New Year greetings, it uses the current year on January 1–3 and the upcoming year thereafter. A December 31 event keeps its date even when the headline welcomes the next year.

Spring Festival greetings use the zodiac animal of the upcoming Lunar New Year and keep it through the Lantern Festival. On the 16th day of the first lunar month, the default switches to the next celebration.

Greetings normally show the year once. If you specify only an animal, the agent uses it without adding a year. You can also request exact copy or omit the printed year while keeping the artwork. The [offline helper](scripts/festival_year.py) uses Python 3.8+ and includes Spring Festival dates for 2020–2050. The [timing rules](references/festivals/timing.md) explain how to handle other dates and conflicting instructions.

```text
Create a Spring Festival greeting with the headline "Happy Lunar New Year". Pick the style.
--style cny-zodiac-lantern Show the zodiac lantern. Print only "NIGHT OF LIGHTS".
--style ny-flip-type Make the incoming year the focus of a New Year poster.
```

### Spring Festival zodiac posters

For a calligraphic greeting, choose ink wash (`cny-ink-zodiac`). The examples below show how paper cutting, lantern craft, painted clay and gold foil suit different occasions.

![Four English Year of the Goat posters rendered with GPT-Image in paper cutting, lantern craft, painted clay and gold foil](examples/festivals/spring-zodiac-en.jpg)

The briefs left the year and animal open, so the skill used the local date to select **2027, the Year of the Goat**. Select a style ID to view the full-size poster.

| Style | Poster | Best for |
|---|---|---|
| Paper cutting | [`cny-zodiac-cutpaper`](examples/festivals/zodiac/en/cny-zodiac-cutpaper.jpg) | Greeting cards and folk art |
| Lantern craft | [`cny-zodiac-lantern`](examples/festivals/zodiac/en/cny-zodiac-lantern.jpg) | Lantern fairs and night walks |
| Painted clay | [`cny-zodiac-clay`](examples/festivals/zodiac/en/cny-zodiac-clay.jpg) | Family greetings and gifts |
| Gold foil | [`cny-zodiac-foil`](examples/festivals/zodiac/en/cny-zodiac-foil.jpg) | Brand greetings and premium packaging |

[Compare the Chinese H3 Image examples](examples/festivals/spring-zodiac.jpg).

## Reference images

Attach the files and tell the agent what each one is for. The [reference guide](references/reference-assets.md) covers two routes that can be combined in one poster.

- **Products, portraits, scenes and layout references** go to an image tool that accepts reference images. Check the result against the original for likeness, shape and label details.
- **QR codes and logos that must stay exact** stay out of the generation request. The prompt reserves space and [the overlay script](scripts/composite_overlay.py) places the supplied assets on the rendered image.

The QR codes in the first two examples link to [SummaGraph](https://www.summagraph.com/). Open the full image to scan them.

| Brief and input assets | English · GPT-Image | Chinese · H3 Image |
|---|:-:|:-:|
| **1. Product Photo + Scannable QR Code**<br />`editorial-hero-photo`<br /><br /><img src="examples/ref-cases/assets/coffee_tin.jpg" width="110" alt="Product photo" /> <img src="examples/ref-cases/assets/qr-summagraph.png" width="110" alt="summagraph.com QR code" /><br /><sub>The product photo guides the render. The script places the QR code in the lower right.</sub> | <img src="examples/ref-cases/case1-product-qr-en.jpg" width="200" alt="Product + QR EN" /> | <img src="examples/ref-cases/case1-product-qr-zh.jpg" width="200" alt="Product + QR ZH" /> |
| **2. Pure Text Base + Strict Brand Logo + Scannable QR Code**<br />`luxury-editorial`<br /><br /><img src="examples/ref-cases/assets/logo_atelier_dark.png" width="140" alt="Brand logo" /><br /><img src="examples/ref-cases/assets/qr-summagraph.png" width="110" alt="summagraph.com QR code" /><br /><sub>The model creates the background from text. The script adds the logo at the top left and the QR code at the bottom right.</sub> | <img src="examples/ref-cases/case2-logo-qr-pure-en.jpg" width="200" alt="Logo + QR EN" /> | <img src="examples/ref-cases/case2-logo-qr-pure-zh.jpg" width="200" alt="Logo + QR ZH" /> |
| **3. Portrait Photo + Strict Brand Logo**<br />`magazine-type-layer`<br /><br /><img src="examples/ref-cases/assets/speaker_portrait.jpg" width="110" alt="Speaker portrait" /><br /><img src="examples/ref-cases/assets/logo_atelier_dark.png" width="140" alt="Brand logo" /><br /><sub>The portrait guides the cover image. The script adds the original logo at the bottom left.</sub> | <img src="examples/ref-cases/case3-portrait-logo-en.jpg" width="200" alt="Portrait + Logo EN" /> | <img src="examples/ref-cases/case3-portrait-logo-zh.jpg" width="200" alt="Portrait + Logo ZH" /> |

## Requirements

- Use an agent that can read skills and inspect images. A connected image tool is required to render a poster. With no renderer, the agent can still save the prompt for use elsewhere.
- For product, portrait, scene or layout references, choose an image tool that accepts image inputs.
- For QR codes and original logos, install Python 3.8+ and Pillow with `python3 -m pip install "Pillow>=9.1"`. Optional `opencv-python` enables automatic QR decoding. Verify the destination on the final exported image.

## Installation

Using Node.js and the Skills CLI, run

```bash
npx skills add howardz27/poster-generator-skill
```

<details>
<summary>Manual installation for Codex, Claude Code, Pi and other agents</summary>

Clone into a skill directory your agent reads. Choose one destination.

| Client | User directory | Project directory |
|---|---|---|
| Codex and compatible clients | `~/.agents/skills/poster-generator` | `.agents/skills/poster-generator` |
| Claude Code | `~/.claude/skills/poster-generator` | `.claude/skills/poster-generator` |
| Pi | `~/.pi/agent/skills/poster-generator` | `.pi/skills/poster-generator` |
| [Antigravity](https://antigravity.google/docs/skills/) | `~/.gemini/config/skills/poster-generator` | `.agents/skills/poster-generator` |

```bash
git clone https://github.com/howardz27/poster-generator-skill.git ~/.agents/skills/poster-generator
```

With Pi you can also load a local checkout explicitly using `pi --skill ./poster-generator-skill`. Start a new session if your agent has not picked up the skill.

</details>

## Usage and options

Describe the job in natural language or invoke `$poster-generator` in Codex or `/poster-generator` in Claude Code. Include any of the following options in your message.

| Option | Behavior |
|---|---|
| `--style` | Choose a [general](references/style-index.md) or [holiday](references/festivals/index.md) style ID. |
| `--festival` | Select `christmas`, `new-year`, `spring-festival` or `valentine`. |
| `--aspect` | Defaults to `3:4`. Also accepts `9:16`, `2:3`, `4:5`, `1:1` and `16:9`. The tool may use its closest available size. |
| `--lang` | Defaults to the language of your brief. Use `en`, `zh` or another target language. |
| `--backend` | Name an image tool or model available to your agent. The sample models are optional. |
| `--ref` | Supply image paths or attach the files directly. |

To save preferences, put an `EXTEND.md` file in `.baoyu-skills/poster-generator/` in the project or your home directory. Project preferences take priority.

## Output

```text
poster/{topic-slug}/
├── source-{slug}.md       # Original brief
├── prompts/poster.md      # Image prompt
├── poster_raw.png         # Base image for QR or logo overlays only
└── poster.png             # Finished poster
```

When a render is retried, keep both versions and their prompts for comparison.

## More from SummaGraph

[Online poster generator](https://www.summagraph.com/poster) · [Editable infographic studio](https://www.summagraph.com/editable-ai-infographic-generator) · [Infographic tool comparison](https://www.summagraph.com/best-ai-infographic-generators) · [Agent skills and API](https://www.summagraph.com/agents)

## Contributing

Open a pull request against `main`. For a general style, add `references/styles/<id>.md` with locked genes, theme variables and trigger anchors. Register the ID in the [style index](references/style-index.md). For a holiday style, update its pack and the [holiday index](references/festivals/index.md). Keep the rules in Markdown, independent of any specific image model. Include a test brief and update the two galleries if their contents change.

## License

[MIT](LICENSE)
