# Integrated Generation Playbook

## Route A — Native full-poster generation
Use when the headline is short and the model can render the required script reliably.

Prompt structure:
1. Deliverable and exact canvas/aspect ratio.
2. One-sentence visual thesis.
3. Exact required text in quotation marks; explicitly prohibit substitutions, extra text and pseudo-glyphs.
4. Typography art direction: type character, scale, line breaks, shape, material, placement and hierarchy.
5. Hero image and composition: foreground/midground/background, camera, perspective, negative space.
6. Explicit text-image interaction: overlap, spatial embedding, shared light/material, path or shape echo.
7. Palette, light and print/photographic finish.
8. Safe margins and thumbnail legibility.
9. Negative constraints: no watermark, random lettering, fake UI, unrelated icons, extra copy, spelling variants.

Generate candidates, inspect glyphs individually, and reject incorrect text. Do not rely on OCR alone for Chinese; visually compare every character with the approved string.

## Route B — Designed typography + image co-composition
Use for long Chinese text, exact names/numbers or when native text generation is unreliable.

1. Design the title as a visual object (font, line breaks, scale, mask, geometry, material, baseline, negative space).
2. Create a type silhouette/mask or transparent typography render.
3. Generate the scene with explicit geometry reserved for that type object. The prompt must describe how the scene interacts with the title, not simply request empty space for text.
4. Composite with deliberate depth: selected strokes may pass behind/in front of subject; add consistent light, texture, perspective or shared geometry.
5. Use local correction for only the elements that need exactness.
6. Inspect at final size and thumbnail.

## Route C — Hybrid correction
When the generated poster has strong art direction but incorrect glyphs:
- preserve composition and visual intent;
- identify only the wrong glyphs;
- replace with matching type style, not a generic default font;
- match scale, perspective, material, edge softness, grain and light;
- reconstruct occlusion where a subject crosses the letters;
- verify the entire exact string after repair.

## Prompt template

**VISUAL THESIS:** [one concise sentence]

**EXACT COPY:** [verbatim approved strings]

**TYPOGRAPHY:** [display type category, weight, scale, line breaks, material, shape behavior, location]

**HERO IMAGE:** [subject, camera, framing, depth, light]

**INTEGRATION MECHANISM:** [precise relationship and visible interaction]

**COMPOSITION:** [focal point, eye path, negative space, margins]

**PALETTE / FINISH:** [base, accent, neutrals, surface, grain]

**DO NOT:** [extra text, incorrect glyphs, fake evidence/UI, logos, cliché props, watermark]

## Tool honesty
A skill can define the workflow and prompt, but cannot itself guarantee a specific image model, model version, exact text fidelity or number of iterations. State which generation and inspection steps were actually performed.
