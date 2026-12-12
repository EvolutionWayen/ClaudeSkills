# Adaptive Style Selection — V2

## Keep three decisions separate

- **Subject category:** what the article is about (technology, finance, people, culture).
- **Narrative archetype:** why the reader cares (conflict, result, journey, tutorial, evidence, insight, interview, comparison).
- **Visual style:** how the cover looks (editorial, technology, luxury, finance, human, knowledge, culture).

Never infer the whole design from a single keyword. An article mentioning AI is not automatically a neon technology poster.

## Decision order

1. Explicit user instruction.
2. Supplied brand system or reference cover.
3. Article truth, reader and promise.
4. Narrative archetype and emotional register.
5. Platform and available authentic assets.
6. Style card and layout library.

## Style routing

| Style ID | Use when | Visual language | Common failure to avoid |
|---|---|---|---|
| `business-luxury` | Enterprise, leadership, premium service, recruiting | Restrained palette, confident grid, crafted photography | Generic gold gradients and fake luxury |
| `technology-future` | Technology itself is the subject or visual mechanism | Precise light, technical depth, controlled blue/cyan or neutral tones | Circuit-board wallpaper, random glow, fake UI |
| `minimal-editorial` | Essays, opinion, long-form analysis | Strong typography, whitespace, editorial grid | Empty minimalism without a meaningful idea |
| `finance-news` | Market, economy, policy, verified data | Ink/cream/red, data hierarchy, disciplined chart language | Stock-market clichés and unsupported numbers |
| `human-interview` | A real person and their experience are central | Authentic portrait, warm/cinematic light, human scale | Generic stock portraits |
| `knowledge-visual` | A concept, framework or mechanism needs explaining | One legible diagram/metaphor, structured color | Tiny infographic with too many labels |
| `culture-lifestyle` | Place, food, art, travel or sensory experience | Editorial photography, materiality, expressive restraint | Topic-symbol collage and tourist clichés |

## Tie-breaking

- A real person's journey dominates → `human-interview`.
- Verified data dominates → `finance-news`.
- A product or technical mechanism is central → `technology-future`.
- The thesis is stronger than any object → `minimal-editorial`.
- A framework/process is the reader promise → `knowledge-visual`.
- Premium organizational message → `business-luxury`.
- Sensory place/culture experience → `culture-lifestyle`.

## Anti-default rule

Before choosing technology-future, ask whether the article is actually about a technology concept or about a human problem involving technology. For a personal troubleshooting story, consider human-interview, minimal-editorial or a hybrid editorial treatment. Preserve the technology object as evidence, not as a license for generic neon decoration.

## Art direction output

```yaml
subject_category: technology
narrative_archetype: conflict-suspense
style: minimal-editorial # or a justified hybrid
layout: L01-split-left-right
reason: "The story is a real account of a paid service blocked by account-region eligibility."
visual_hook: "A single AI product access screen stopped by a region barrier."
focal_subject: "One laptop / product panel; no invented interface copy."
composition: "Large title field on left, one restrained hero on right."
palette: ["ink navy", "warm white", "single signal red"]
type: "bold Chinese sans, two levels, restrained emphasis"
avoid: ["tourism collage", "decorative icon sequence", "fake Google UI", "red brush banner"]
```
