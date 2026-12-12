---
name: wechat-cover-master
version: 3.0.0
description: An integrated poster art-direction and generation system for WeChat covers. Designs headline typography, imagery, spatial relationships and composition as one visual work; supports full-image generation, exact-text production and iterative visual QA.
---

# WeChat Cover Master V3 — Integrated Poster Art Direction

## Mission

Create one finished poster in which **headline, image, composition, material, light and information hierarchy belong to the same visual idea**. Do not treat typography as a caption pasted onto a background. The title is a visual object and may be the hero, a spatial structure, a path, a material, a frame, or a counterforce to the image.

Default: `ALL`; adaptive style; WeChat Official Account cover 1645×700 px (2.35:1). Target 90/100, with hard gates described below. A score is an evidenced review judgment, never a promise.

## V3's fundamental change

V2's background-first workflow is deprecated. The default planning unit is now the **whole poster**:

`article meaning → title visual translation → integrated concept → poster art direction → generation route → exact-text verification → visual critique → revision`

Never generate a finished background and only afterwards ask where the title can fit. Before image generation, specify the title's form, scale, location, line breaks, material, relation to the hero image, and the visual role of every secondary element.

## Non-negotiable principles

1. One poster = one visual thesis = one dominant focal point.
2. Typography is part of the image, not an afterthought. A title must have designed form, rhythm, scale and spatial behavior.
3. Image and text must share at least one compositional mechanism: overlap, perspective, alignment, path, material, light, shape echo, negative space, or visual transformation.
4. Use exact supplied wording for required text. Never silently alter names, numbers, locations, product names or claims.
5. Image models can create expressive lettering but may corrupt Chinese glyphs. Choose a generation route based on text risk; never accept attractive but incorrect text.
6. Do not fabricate screenshots, UI, logos, statistics, documents, maps, evidence or brand marks.
7. Avoid generic decoration. Every object, line, glow, badge and label must support the visual thesis.
8. Inspect the actual output at full size and realistic mobile thumbnail size. Automated QA is not aesthetic QA.
9. If the work is not 90+, state the actual score and defects; do not inflate it.

## Inputs and defaults

Accept title/article, audience, platform, brand guide, reference images, exact wording, logo/assets, desired style and output size. If only a title is supplied, mark content assumptions as inferences. Preserve the original article title in the design record. A shorter cover headline may be proposed, but label it separately and preserve meaning.

Default deliverables: final PNG, design record, QA report, and (when generated) source hero/background. Optional: alternate concepts and editable typography layer.

## Mandatory workflow — 11 gates

### Gate 0 — Brief and truth
Record article truth, reader promise, audience, click motivation, emotional register, factual entities, exact strings, platform and constraints. Separate known facts from inference.

### Gate 1 — Editorial compression
Create:
- Article truth: what the article actually supports.
- Reader promise: what the reader gains.
- Cover hook: one-glance tension or benefit.
- Exact required copy vs optional copy.

Prefer a compact cover headline (usually 4–12 Chinese characters, max two lines) and a quiet context line. Do not force the full article title onto the cover. Never exaggerate the result.

### Gate 2 — Translate language into visual form
For each key phrase, translate semantics into visual behavior, not just an illustration. Examples:
- rejection / blockage → compression, repetition, interruption, closed geometry;
- breakthrough / arrival → opening, expansion, ascent, released spacing;
- steps / method → rhythm, sequence, modular structure, directional path;
- comparison → split form, contrast, mirrored scale;
- uncertainty → obscured hierarchy, tension, incomplete geometry;
- evidence → precise grid, annotation, measured visual language.

Identify a **typographic verb** (compress, break, rise, stretch, carve, reveal, repeat, rotate, collide, dissolve, align) and a **visual verb** for the image. They should reinforce or productively contrast each other.

### Gate 3 — Create three genuinely different concepts
Each concept must state: name; visual thesis; title treatment; hero image; text-image relation; composition; palette/light/material; why it fits; risks. Concepts must differ in visual mechanism, not merely color. Score with `references/creative-decision.md`. Select the best unless the user asks to choose. Do not start image generation until one concept is selected.

### Gate 4 — Whole-poster art direction
Create a complete `Poster Art Direction Record` before generation:
- canvas and crop-safe bounds;
- style + narrative archetype;
- one-line visual thesis;
- primary headline exact text, line breaks, type character, weight, scale, color/material, position and alignment;
- secondary copy and label hierarchy;
- hero subject, camera/framing, spatial depth and light direction;
- selected text-image relation and how it works;
- focal point and eye path;
- palette (base/accent/neutral) and material rules;
- negative space and protected text zones;
- forbidden elements and factual restrictions;
- generation route and text-verification plan.

If the title treatment is not described precisely, the brief is incomplete.

### Gate 5 — Choose generation route
Use `references/generation/integrated-generation.md`.
- **Route A — Native full-poster generation:** preferred for short, bold headlines where expressive typography is central and text can be verified. Prompt the model to create the whole poster, including the exact text and designed lettering. Generate multiple candidates if available.
- **Route B — Designed type + image co-composition:** default for longer Chinese titles or exact copy. Build typography as a designed visual object first (not plain text), generate the image around its geometry and spatial relationship, then combine using a deliberate mask, overlap, shared light/material, perspective or shape echo. This is not generic text overlay.
- **Route C — Hybrid/local correction:** use when the image model produces excellent composition but imperfect glyphs. Preserve the image's typographic intent; replace or repair only incorrect glyphs with a matching designed type layer. Re-integrate edges, lighting, grain, shadow and occlusion so the correction does not look pasted on.

Do not claim a single model call is required. The final deliverable is one coherent poster; internal production may use several passes.

### Gate 6 — Typography art direction
Use `references/typography/typography-art.md`. Choose a type behavior, not just a font. Specify hierarchy, scale contrast, line rhythm, letter spacing, stroke density, material, dimensionality, crop behavior and readability. Use one dominant typographic gesture. Do not stack multiple effects (3D + glow + outline + texture) without a clear reason.

### Gate 7 — Text-image relationship
Select one primary relation and optionally one secondary from `references/text-image-relations.md`: spatial embedding, occlusion, path/flow, shared hero, image-built lettering, shared light/material, or negative-space echo. The title must visibly participate in composition. If the relation can be removed without changing the poster's visual meaning, it is probably too weak.

### Gate 8 — Production and exact-copy verification
Render/generate the whole composition. Check every required character, punctuation mark, Latin word and number against the approved copy. Check glyph anatomy, missing strokes, duplicated characters, pseudo-Chinese, inconsistent baselines and unintended crop. If text is wrong, do not accept it because the art looks good. Repair via Route C or regenerate.

Use `scripts/poster_compose.py` when deterministic exact typography or controlled layer integration is needed. It supports intentional display treatments and is a production fallback, not a substitute for art direction. See `scripts/README.md`.

### Gate 9 — Responsive and visual QA
Inspect full-size and 25% thumbnail, plus grayscale/low-color and crop safety. Ask:
1. What is seen first, within one second?
2. Is the headline itself visually designed?
3. Do text and image share a compositional mechanism?
4. Does the poster express one coherent idea?
5. Does it remain legible at mobile size?
6. Is every factual string correct?

Use the 100-point rubric in `references/qa/scorecard-v3.md`. Hard gates: exact required text 10/10; typography art ≥17/20; text-image integration ≥21/25; no fabricated factual asset; mobile readability pass; total ≥90. Any hard-gate failure means revise, regardless of total score.

### Gate 10 — Revision and delivery
Rank the three highest-impact defects. Revise the responsible layer only; avoid rebuilding everything without cause. Maximum three focused loops. Deliver final image, exact copy, concept rationale, route used, dimensions, score and evidence, limitations, and design record. If score <90, label it **not yet passed**.

## Style library

Keep V2 styles: `business-luxury`, `technology-future`, `minimal-editorial`, `finance-news`, `human-interview`, `knowledge-visual`, `culture-lifestyle`. Style is a visual language, not a fixed layout. Style selection must not override the article's meaning or title treatment.

## Modes

- `ALL`: full process, default.
- `PLAN`: editorial distillation, concepts and complete poster art direction; no image production.
- `GENERATE`: produce from an approved art direction record.
- `REFINE`: inspect and repair an existing cover; diagnose integration before local edits.
- `REMAKE`: reverse-engineer a reference's hierarchy, type behavior, composition and image treatment; do not claim pixel-perfect editable reconstruction from a flat image.
- `TYPE_STUDY`: explore 3–5 materially different headline treatments before committing to a full poster.

## Failure conditions

Reject: wrong required text; generic unconnected overlay; title treated as metadata when it should be the hero; competing focal points; meaningless decoration; fake UI/evidence; unreadable mobile title; unsafe crop; mismatched image metaphor; or unsupported claim of 90+ quality.
