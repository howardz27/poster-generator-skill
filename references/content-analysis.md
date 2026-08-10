# Poster Content Analysis

Use this reference to turn any source text into `analysis.md`. The goal is not to summarize everything; it is to extract the information that can become a clear poster.

## 1. Identify the Input

Classify the source before extracting content:

- **Type**: event, product, promotion, course, recruitment, report, brand, public-interest, quote, announcement, multi-topic, messy text, long-form text.
- **Purpose**: inform, promote, sell, invite, recruit, announce, educate, persuade, or express brand mood.
- **Audience**: who the poster needs to speak to.
- **Channel**: social feed, story, print poster, banner, internal notice, product ad, event invite.
- **Language**: source language and requested output language.
- **Constraints**: required copy, brand rules, visual assets, aspect ratio, backend, user design instructions.

## 2. Choose the Poster Mainline

A poster needs one mainline. If the source has multiple topics, choose the one most aligned with the user's request.

Use this priority order:

1. Explicit user instruction.
2. Clear CTA or conversion goal.
3. Event/product/campaign title.
4. Most repeated or most specific theme.
5. Best single-message poster angle.

If two mainlines are equally valid and the choice changes the poster meaning, ask the user before generating.

## 3. Extract Poster Fields

Extract only fields that help the poster communicate.

### Must Consider

- **Main headline**: shortest accurate title or offer.
- **Subheadline**: one supporting line when useful.
- **Key points**: up to 3-5 concise benefits, facts, or details.
- **CTA**: register, buy, attend, scan, learn more, download, apply.
- **Metadata**: date, time, location, price, speaker, brand, product, URL.
- **Visual subject**: product, person, venue, object, mood, symbol, or abstract concept.
- **Tone**: premium, energetic, calm, playful, technical, editorial, urgent, warm.
- **Missing fields**: important information not present in the source.

### Exclude by Default

- Repeated boilerplate.
- Legal or operational details unless required.
- Long paragraphs that cannot fit on a poster.
- Multiple CTAs competing with each other.
- Internal notes, chat noise, signatures, timestamps, navigation text.

## 4. Control Information Density

Classify extracted content into three buckets:

- **Must show**: headline, key offer/message, required time/place/CTA.
- **Can show**: secondary benefits, short context, supporting labels.
- **Do not show**: background explanation, redundant details, low-priority paragraphs.

For long text:

- Use 1 main headline.
- Use 0-1 subheadline.
- Use at most 3-5 key points.
- Move details to footer-style metadata.
- Prefer a concept poster if exact copy would overload the layout.

## 5. Missing Information Policy

Do not invent facts.

- If missing fields are not essential, continue and mark them as omitted.
- If the poster goal depends on a missing field, ask the user.
- If no CTA exists, use a neutral action such as "Learn more" only when the user allows rewriting or the source implies it.
- If exact text rendering matters, keep required copy short and flag post-editing risk.

## 6. `analysis.md` Output Format

```markdown
# Analysis

## Input

- Type:
- Purpose:
- Audience:
- Channel:
- Source language:
- Output language:
- User instructions:

## Poster Mainline

- Mainline:
- Reason:
- Desired action:

## Extracted Fields

- Main headline:
- Subheadline:
- Key points:
- CTA:
- Metadata:
- Visual subject:
- Tone:

## Information Priority

- Must show:
- Can show:
- Do not show:

## Missing / Ambiguous

- Missing fields:
- Ambiguities:
- Ask user before proceeding: yes/no

## Recommended Direction

- Composition needs:
- Style candidates:
- Aspect ratio candidates:

## Internal Production Record

- Composition reference:
- Resolution source: cli-override / legacy-extend / auto / fallback
- Selection signals:
```
