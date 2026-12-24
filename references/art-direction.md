# Art Direction: Gene vs. Variable Separation

Every poster combines **two layers**:
- **Locked Genes** (from `references/styles/<style>.md`): medium, tactile craft, typography skeleton, contrast rule, and de-themed trigger anchors.
- **Dynamic Variables** (decided freshly here for each brief): design device, theme palette, composition skeleton, and decorative restraint.

---

## 1. Design Device（设计装置：把主题物变成“意象”）

A strong poster is not "a nice photo + text on top." Invent **one** concrete visual device that connects the subject and the headline:

- **Scale Shift / Macro World**: Enlarge an everyday object into a landscape or map (e.g., feather becomes birdwatching trail, leaf becomes mountain river).
- **Cutout / Window / Layer Reveal**: Cut open a surface or letterform to reveal a second world inside (e.g., paper cut reveals mural, sleeve silhouette opens into a scroll of city + birds).
- **Kinetic Type-Subject Interlock**: Forefront splash, rim, hand, or flying particles pass **in front of** one edge of the display headline while the rest sits behind, fusing type and image into one plane.
- **Physical Carrier**: Let a real object carry the copy naturally (envelope card, torn notice board, tilted product spec sheet).
- **Causal Micro-Story**: Tiny figures perform one unmistakable physical action on a giant object.

> Rule: **One poster, one visual device.** Do not stack two unrelated metaphors.

---

## 2. Composition Skeletons（构图骨架随内容与画幅动态变化）

### General Mode · 从画面关系决定版式

先在心里试两种明显不同的取景，选缩小后仍能看清主题、标题且容得下原文的一种。只把选定方案写进提示词。风格卡决定层次和笔触，用户指定的位置、文字和主体完整性优先。

- **轮廓**。用一句话说清最先看见的形、它从哪一边进入、在哪里停。明确一处视觉重心和一片安静的形状。前后景靠大小、遮挡或虚实分开，避免把同样大的小物铺满四周。
- **字与图**。给标题找一处具体依托，如顺着斜切面收笔、与门洞共用一边、隔着纸白与小景相望。只有风格需要时才穿插，明确谁在前，交叠限于不影响辨字的外缘。正文永远落在稳定、干净的色面。
- **信息**。先读标题，再读最有用的一项事实，最后读细节。选一条主对齐线，重复相同的边距和组内间距。短文案让背景连起来。长文案按语义分行或分栏，为原文中的各项信息留出足够行高，缩减装饰，避免把整串信息缩成最底下一条细线。
- **画幅**。窄竖幅让视线沿主题动作上下转折，长标题按词义换行。横幅沿长边展开动作，文字落在另一侧或相邻静区。方幅借对角或偏心平衡。信封等轴对称装置保留中轴，随画幅重排内文。
- **色与质感**。先分明暗，再从主题提取主色。把最亮的反光、最浓的套色或最清晰的笔触放在关键接触处，其他区域退一步。平面印刷保留平面，留白风格让纸色参与造型。

### Bleed & Subject Integrity Boundary（出血边界：主体完整 vs 氛围出血）
Off-edge bleed creates scale and kinetic energy, but **distinguish what should bleed from what must stay whole**:
- **Food, drinks & tactile macro subjects** (pastries, coffee crema, fabrics, botanical textures): bold off-edge subject bleed is encouraged—the visual hook is appetite and surface texture rather than full outline.
- **Industrial products, footwear, apparel, 3C hardware & packaged goods** (sneakers, bottles, audio gear, cosmetics, new-product launches): keep the **core product silhouette 90–100% intact inside the frame** so its complete form and key selling features are unmistakable; achieve off-edge bleed and kinetic tension through **splashes, dry-brush strokes, light beams, shadows, background color blocks, or oversized display type** instead of cropping off the product body.
- **User-supplied product/portrait reference images**: strictly preserve the full recognizable silhouette of the supplied subject—never crop away essential parts of the user's product.

---

## 3. Theme Palette（主题色盘动态生成）

Respect the style card's **contrast rule** (e.g., "deep dark ground + 1 saturated primary + 1 sharp accent" or "warm aged paper + ink black + 2 print spot colors"), **not** a fixed color set:
- Match colors to the subject's real-world emotion (e.g., electric cobalt + neon yellow for running shoes; charcoal + magenta + silver for rock livehouse; espresso brown + amber orange + cream for dark-roast coffee; matcha green + warm milk white for matcha latte).
- Keep total dominant colors to **4 maximum** so the poster feels designer-controlled rather than chaotic.

---

## 4. Decorative Restraint（信息决定装饰，禁止强塞套壳）

- **Only include badges, stamps, price boxes, or leader lines if the brief provides matching facts** (e.g., a price `¥999`, a series name, or 3 product specs).
- Never invent QR codes, brand logos, dates, prices, or clickable UI buttons.

---

## 5. Visual QA Checklist (Mandatory After Rendering)

Inspect `poster.png` directly via image reading:
1. **Exact Copy**: Check every single Chinese character, English word, number, and symbol against `source-{slug}.md`. Catch any duplicated word (e.g., `RUN WITH US US`) or dropped stroke.
2. **Spatial Integrity**: Verify the main subject does not cut a headline word in half unreadably; verify industrial/packaged product heroes remain 90–100% intact (not awkwardly sliced off at the frame edge); verify small copy has clean contrast against its local background.
3. **Style Fidelity**: Verify tactile texture (paper grain, halftone dots, hard side light, brush drag) is actually visible—not degraded into smooth generic AI illustration or stock photography.
4. **No Hallucinations**: Inspect the margins, small type and scene details for invented dates, timestamps, signatures, QR codes, watermarks, fake logos or prompt instructions.
