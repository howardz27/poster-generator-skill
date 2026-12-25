# Art Direction: Gene vs. Variable Separation

> **Reference-Style Override (`--style reference-style`)**: When a `style_layout` reference is active, the **inspected Reference Visual DNA** (from `references/reference-assets.md` Section 2B–2C) locks every dimension inside the user's requested scope (medium, texture, color ratios, typography anatomy, alignment axis, composition skeleton, visual device). **Do NOT override locked reference choices with default skeletons, palettes, or invented devices below.** Use this guide ONLY for dimensions left open by the reference and brief (e.g., recomposing a vertical style reference for a 16:9 landscape aspect, or redistributing hero visual weight when unsupported reference elements are omitted).

For catalog styles (Pure Text-Only or explicit `--style <id>`), every poster combines **two layers**:
- **Locked Genes** (from `references/styles/<style>.md`): medium, tactile craft, typography skeleton, contrast rule, and de-themed trigger anchors.
- **Dynamic Variables** (decided freshly here for each brief): design device, theme palette, composition skeleton, and decorative restraint.

---

## 1. Design Device（设计装置：把主题物变成“意象”）

Where the brief and reference leave the concept open, a strong poster is not "a nice photo + text on top." Invent **one** concrete visual device that connects the subject and the headline (while keeping real products, portraits, and brand marks intact):

- **Scale Shift / Macro World**: Enlarge an everyday object into a landscape or map (e.g., feather becomes birdwatching trail, leaf becomes mountain river).
- **Cutout / Window / Layer Reveal**: Cut open a surface or letterform to reveal a second world inside (e.g., paper cut reveals mural, sleeve silhouette opens into a scroll of city + birds).
- **Kinetic Type-Subject Interlock**: Forefront splash, rim, hand, or flying particles pass **in front of** one edge of the display headline while the rest sits behind, fusing type and image into one plane.
- **Physical Carrier**: Let a real object carry the copy naturally (envelope card, torn notice board, tilted product spec sheet).
- **Causal Micro-Story**: Tiny figures perform one unmistakable physical action on a giant object.

> Rule: **One poster, one visual device.** Do not stack two unrelated metaphors. In Full Style Transfer mode, carry over the reference poster's own visual device instead of inventing a competing one.

---

## 2. Composition Skeletons（构图骨架随内容与画幅动态变化）

When the layout is open (catalog style, Style-Only cross-aspect, or Palette-Only), pick the skeleton that best serves the brief's copy density and `--aspect`:

| Skeleton | Best For | Key Execution Rule |
|---|---|---|
| **上下三明治（Top-Bottom Sandwich）** | Short 2-part title + strong central hero (product, guitar, drink, gear) | Giant full-width headline at top and bottom; hero cuts diagonally across center without breaking essential glyphs. |
| **左右破框对撞（Left-Right Clash）** | High-energy launches, sports, 16:9 / 3:4 dynamic topics | Stacked bold display type anchors one side; subject lunges in from the opposite edge with kinetic bleed. |
| **居中爆发穿插（Centered Eruption）** | Food/drink splash, iconic single hero, 1:1 / 4:5 | Hero dominates lower-center; splash/steam/rays shoot upward right through the headline strokes; small copy flanks left/right dark zones. |
| **上下二分叙事（Horizon / Sky-Ground Split）** | Outdoor, routes, gouache scenes, hand-drawn boards | Upper 35–40% carries open sky/title; lower 60–65% carries full-bleed scene or torn-paper info panel. |
| **剪影/斜带叙事（Silhouette + Diagonal Band）** | Cultural, public advocacy, conceptual posters | Oversized dark silhouette bleeds left/bottom; diagonal light band cuts across to hold micro-story; bold title anchors bottom. |
| **编辑网格 / 留白偏心（Off-Center Editorial）** | Luxury, exhibitions, dense schedules, portraits | Hero sits off-center in natural light; quiet continuous wall/paper plane carries disciplined typographic hierarchy. |

### Aspect Ratio Adaptation
With a locked layout reference, preserve reading order, alignment axis, relative prominence, and open-space placement while adapting spacing cleanly to `--aspect`. For open layouts (including Style-Only cross-aspect transfer):
- **Portrait (`3:4`, `2:3`, `9:16`)**: Vertical flow, stacked or top/bottom headline, generous edge bleed for backgrounds, dynamic accents, or texture close-ups (while respecting the Bleed Boundary below).
- **Landscape (`4:3`, `3:2`, `16:9`)**: Switch immediately to left-right split (hero on one half, typographic hierarchy on the other); never squeeze a vertical stack into 16:9.
- **Square (`1:1`)**: Tight centered hero or bold diagonal split with minimal copy groups.

### Logo vs. Main Visual & Missing-Element Handling
When a layout reference includes a composite hero (e.g., a hand holding a smartphone + floating feature cards) and the brief omits feature cards or forbids fabricating app UI screens:
- Remove unsupported copy, floating feature cards, URLs, and invented UI elements (search bars, fake charts, buttons, menus) completely.
- **Never blow up a brand logo into a giant 60–90% standalone hero visual.** Keep any supplied `strict_logo` at a refined, designer-authentic brand-mark scale (~14%–28% of poster width).
- Preserve the reference's **clean physical device/hand-held staging** as the hero visual (with a **pure solid-color brand splash screen** displaying ONLY the official logo at realistic app-icon scale and zero fabricated UI chrome), OR—for non-app posters—let an authentic subject illustration/photo or disciplined architectural typography carry the main visual while keeping the logo secondary.

### Bleed & Subject Integrity Boundary（出血边界：主体完整 vs 氛围出血）
Off-edge bleed creates scale and kinetic energy, but **distinguish what should bleed from what must stay whole**:
- **Food, drinks & tactile macro subjects** (pastries, coffee crema, fabrics, botanical textures): bold off-edge subject bleed is encouraged—the visual hook is appetite and surface texture rather than full outline.
- **Industrial products, footwear, apparel, 3C hardware & packaged goods** (sneakers, bottles, audio gear, cosmetics, new-product launches): keep the **core product silhouette 90–100% intact inside the frame** so its complete form and key selling features are unmistakable; achieve off-edge bleed and kinetic tension through **splashes, dry-brush strokes, light beams, shadows, background color blocks, or oversized display type** instead of cropping off the product body.
- **User-supplied product/portrait/logo reference images**: strictly preserve the full recognizable silhouette (and original backing shape, if part of brand artwork) of the supplied subject—never crop away or distort essential parts.

---

## 3. Theme Palette（主题色盘动态生成）

> **Style-Reference Palette Lock**: When a `style_layout` reference is active and the user has NOT explicitly requested a different/brand color palette, **colors are locked to the reference image** (ground + primary + secondary + small accent ratios)—skip dynamic topic re-coloring below.

When colors are left open by the brief and reference (catalog styles or layout-only with open colors), respect the style card's **contrast rule** (e.g., "deep dark ground + 1 saturated primary + 1 sharp accent" or "warm aged paper + ink black + 2 print spot colors"), **not** a fixed color set:
- Match colors to the subject's real-world emotion (e.g., electric cobalt + neon yellow for running shoes; charcoal + magenta + silver for rock livehouse; espresso brown + amber orange + cream for dark-roast coffee; matcha green + warm milk white for matcha latte).
- Keep total dominant colors to **4 maximum** so the poster feels designer-controlled rather than chaotic.

---

## 4. Decorative Restraint（信息决定装饰，禁止强塞套壳）

- **Only include badges, stamps, price boxes, or leader lines if the brief provides matching facts** (e.g., a price `¥999`, a series name, or 3 product specs).
- Never invent QR codes, brand logos, dates, prices, or clickable UI buttons.

---

## 5. Visual QA Checklist (Mandatory After Rendering)

Inspect `poster.png` directly via image reading:
1. **Exact Copy**: Check every single Chinese character, English word, number, case, and punctuation mark against `source-{slug}.md`. Catch any duplicated word (e.g., `RUN WITH US US`, `听潮露露营`) or dropped punctuation/stroke.
2. **Spatial Integrity**: Verify the main subject does not cut a headline word in half unreadably; verify industrial/packaged product heroes remain 90–100% intact; verify small copy has clean contrast against its local background; for layout references, verify alignment axis, hero placement, and bottom reach match the reference.
3. **Style Fidelity**: Verify tactile texture (paper grain, halftone dots, hard side light, brush drag, clay matte finish) or requested flat cleanliness is actually visible—not degraded into smooth generic AI illustration or stock photography.
4. **No Hallucinations**: Confirm zero unrequested QR codes, watermarks, fake logos, leftover reference stamps/text, or leftover prompt instructions rendered as text.
