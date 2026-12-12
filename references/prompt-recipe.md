# Pure Text-Only Prompt Recipe

This prompt structure is model-agnostic and empirically verified across modern native-typography image backends (e.g., GPT-Image, MiniMax H3, Seedream) for high aesthetic craft and near-100% Chinese/English text accuracy.

---

## Standard 4-Part Prompt Blueprint

Assemble `prompts/poster.md` in this exact order, writing in natural, concrete **Chinese** (for Chinese/bilingual posters) or **English** (for pure English posters):

### Part 1: Opening Genre + Style Anchor (1 sentence)
Immediately lock the medium before describing any objects:
```text
一张【具体题材】海报，【风格中文名】——
```

### Part 2: Style Genes + Theme Variables Scene Block (1 cohesive paragraph)
Write concrete positive visual descriptions—**no percentage coordinates, no "keep 40% completely empty blank area"**:
1. **【风格基因】**: State the card's tactile medium, lighting, ink/paper craft, and font skeleton.
2. **【本次主题变量】**: State this poster's specific **theme palette** (explicitly excluding cliché colors if needed), **composition skeleton**, **subject + concrete action verb + bleed/crop** (e.g., `从右下向左上方大角度蹬踏冲入`, `左右下三边出血`), **type-subject interlock** (e.g., `部分水珠飞跃在左侧白色大字笔画前方`), and **purposeful 2nd-layer craft details** (wordless ticks, halftone shadows, creases, steam).
3. **【触发锚词与画幅】**: Weave the card's de-themed trigger anchors naturally into the scene description (positive visual language first; only add concise material guardrails like `无折痕`/`无褶皱` when the card requires them), followed by orientation & aspect (`竖版9:16。` / `竖版3:4。` / `横版16:9。`).

### Part 3: Verbatim Copy Map (One line per text group)
List every text element inside `“双引号”` with **exact position + typography + color + scale**:
```text
顶部一整行顶天立地冷银白超粗磨损大字：“午夜噪浪”
中下方电吉他琴身下方超大冷银白磨损大字：“现场 LIVE”
电吉他上方品红刷痕边缘一行紧凑冷银白粗体副标：“把音量拧到十”
最底部极简细线票根栏内清晰白字一行：“12.28 20:00 · 育音堂音乐公园 · 预售 ¥120”
```

### Part 4: Strict Verbatim Guardrail Footer (Always include)
```text
画面文字仅使用双引号内的文案，逐字准确、清晰无乱码、每项只出现一次，不画引号，不把设计描述写成文字，不添加二维码、水印、伪造标志或额外按钮。
```

> **User-Supplied Reference Images**: When the user provides product/portrait/style references, a QR code, or a strict brand logo, keep this exact 4-part blueprint and apply the fidelity directives, slot-reservation rules, and conditional guardrail footer from `references/reference-assets.md`. When no user image is provided, use this pure text-only blueprint verbatim.

---

## Proven Trigger Phrases（高频有效锚词库）

### Medium & Texture（媒介与质感）
- **丝网版画**：复古四色平涂丝网版画、细腻旧纸纤维、油墨颗粒、轻微套色错位、绝无平滑数码渐变
- **硬核商业棚拍**：极深暗调硬侧光超近景商业摄影、锐利质感、动态飞溅细节、真实油光与薄蒸汽
- **手绘涂鸦贴纸**：清新纯色纸底、粗黑手写马克笔抖动线条、厚实白色贴纸剪影外边、亮色手绘胶带与撕纸边缘
- **手作黏土**：圆润哑光黏土与厚卡纸微缩立体场景、手工压痕、柔和阴影、玩具般比例、绝无塑料反光
- **水粉绘本**：水粉干刷与蜡笔描边、可见笔触与纸纹、明亮空气感、绝无 3D 塑料感

### Display Typography（字形锚词）
- **冲击磨损字**：超粗压缩艺术大字、笔画方硬有力、带干笔粗糙磨损质感
- **工业怪诞字**：巨幅几何怪诞无衬线黑字、字距极紧、顶天立地撑满全宽、油墨压印颗粒
- **贴纸手写字**：超大粗黑圆润手写体、整组字外围连成一圈厚实白色贴纸白边
- **干笔书法**：粗犷干笔毛笔行草、飞白明显、笔锋枯润变化
- **时尚衬线**：极细高对比现代衬线、粗竖细横反差强烈、疏排大写英文
- **版画粗宋**：厚重米白粗宋体大字、带轻微版画油墨磨损肌理

### Anti-Failure Rules（避坑铁律）
1. **Never write percentage layout boxes** (`左上 15%-40% 留白不画任何东西`): models obey "blank" over "style" and output sterile stock images. Use relative spatial verbs instead (`撑满全宽`、`从左下斜伸出画`、`压在暗部留白处`).
2. **Never leave title font unspecified**: always describe the exact display letterform so the model designs the typography instead of stamping plain system sans-serif.
3. **Keep copy density realistic**: ideal poster has 1 headline + 1 subhead + 1 compact detail group (or 3–6 short bullets). If the brief has >80 Chinese characters of dense prose, summarize non-verbatim prose (when permitted) or widen negative space cleanly.
