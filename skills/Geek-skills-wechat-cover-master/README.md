# WeChat Cover Master V3

**V3 = integrated poster art direction, not background generation plus pasted text.**

## What's new from V2
- Title semantic-to-visual translation and typographic verbs.
- Eight practical typography-art behaviors and a specification checklist.
- Seven explicit text-image relationship mechanisms.
- Three generation routes: native full-poster, designed type/image co-composition, hybrid correction.
- New 100-point scorecard with hard gates for typography and integration.
- Art Direction Record template and a repeatable Google-region benchmark.
- Deterministic composer for designed title treatments when exact text is required.

## Quick start
1. Read `SKILL.md`.
2. For a new title, run `ALL`; for typography exploration, run `TYPE_STUDY`.
3. Complete the Poster Art Direction Record before image generation.
4. Choose Route A/B/C in `references/generation/integrated-generation.md`.
5. Verify exact text and inspect full-size + 25% preview.
6. Run technical QA and score with `references/qa/scorecard-v3.md`.

## Project map
- `references/typography/typography-art.md` — title art direction.
- `references/text-image-relations.md` — integration mechanisms.
- `references/title-visualization.md` — semantics to visual behavior.
- `references/generation/integrated-generation.md` — generation and correction.
- `references/qa/scorecard-v3.md` — integrated quality evaluation.
- `references/poster-art-direction.md` — per-project design record.
- `scripts/poster_compose.py` — deterministic typography layer composer.
- `scripts/qa_cover.py` — technical image checks.

## Requirements
`pip install -r requirements.txt`

For accurate Chinese typography, install a Chinese-capable font and pass `--font /path/to/font.ttf`.

## Important limitation
The scripts do not autonomously call an image-generation model. They provide reproducible type-layer production and QA. The Skill directs the available image-generation capability and requires honest reporting of which steps were actually performed. A 90+ score is a target subject to inspection, not guaranteed by the package.

---

## Repository positioning

**Category:** Design Skills / Social Media Visual Design  
**Skill ID:** `wechat-cover-master`  
**Version:** `3.0.0`

WeChat Cover Master V3 is an integrated art-direction workflow for WeChat Official Account covers. It treats headline typography, imagery, spatial relationships, material, lighting, and information hierarchy as one visual composition. It is not merely a prompt collection or a script that pastes text over a background.

### Capability map

- **Editorial translation:** article truth, reader promise, cover hook, exact copy.
- **Typography art direction:** semantic-to-visual translation, typographic verbs, hierarchy, material, scale, and crop behavior.
- **Text-image integration:** spatial embedding, occlusion, path/flow, shared hero, shared light/material, and negative-space echo.
- **Production routes:** native full-poster generation, designed type/image co-composition, and hybrid/local correction.
- **Quality assurance:** exact-copy verification, mobile-thumbnail review, crop safety, technical checks, and a 100-point scorecard with hard gates.

### Relationship to other repositories

This Skill complements rather than replaces the following projects:

- [`ClaudeSkills`](https://github.com/EvolutionWayen/ClaudeSkills): curated home for reusable Agent Skills.
- [`gzh-design-skill`](https://github.com/EvolutionWayen/gzh-design-skill): WeChat article-body HTML layout and typography.
- [`wechat-formatter`](https://github.com/EvolutionWayen/wechat-formatter): interactive article-formatting workspace.
- [`poster-studio`](https://github.com/EvolutionWayen/poster-studio): poster editing and production workspace.

### Suggested repository location

`EvolutionWayen/ClaudeSkills/skills/Geek-skills-wechat-cover-master/`

### Provenance and licensing

This package is prepared from the owner-supplied `WeChat-Cover-Master-V3.zip`. The supplied archive does not include a root-level `LICENSE` file. No open-source license is asserted here. Before public distribution, review ownership and usage rights for all included benchmark images, screenshots, fonts, and third-party reference assets.
