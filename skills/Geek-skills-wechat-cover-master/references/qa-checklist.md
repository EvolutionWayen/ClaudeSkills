# Quality Assurance — 100 Point Standard

## Hard gates (automatic rejection)
- Any fabricated statistic, screenshot, product UI, logo, attribution or factual claim.
- Wrong product/person/place identity or materially misleading visual promise.
- Headline unreadable at realistic mobile preview.
- Important title/subject clipped by expected crop.
- Corrupted file, wrong export dimensions or unsupported format.

## Visual score

| Dimension | Points | Full-score standard |
|---|---:|---|
| Article relevance and truth | 15 | Specific to the actual article; no misleading promise |
| Creative concept and distinctiveness | 15 | Memorable, specific, not a generic genre cliché |
| Message hierarchy | 15 | One clear headline and one clear focal point |
| Typography and legibility | 15 | Excellent Chinese typesetting, spacing, line breaks and contrast |
| Composition and balance | 10 | Intentional grid, negative space, no collisions |
| Craft and finish | 10 | Refined edges, lighting, image treatment and details |
| Thumbnail performance | 10 | Main message survives 25% / mobile preview |
| Crop resilience | 5 | Critical content safely placed |
| Brand/style fit | 5 | Consistent with explicit brand/reference constraints |
| **Total** | **100** | **Pass: 90+** |

## Minimum dimension gates

- Accuracy: 15/15 (hard gate)
- Typography: at least 12/15
- Thumbnail: at least 8/10
- Crop resilience: at least 4/5
- No hard-gate failure

## Review protocol

1. Run `python scripts/qa_cover.py final.png --platform wechat --review-dir qa/`.
2. Inspect original, thumbnail, grayscale and center-crop images in `qa/`.
3. Review title spelling, Chinese punctuation, Latin product names, logos and factual details manually.
4. Score each dimension with a one-sentence reason. Do not inflate scores to reach 90.
5. If below 90, list the three highest-impact defects, revise, re-render and inspect again.
6. Record final score and remaining limitations.

## Common high-impact defects

- Multiple competing focal points.
- A collage of symbols instead of one meaningful visual.
- Title too long, too small or awkwardly wrapped.
- Decorative label / arrows / badges adding noise.
- Fake product screens or gibberish generated text.
- Generic blue technology background unrelated to the specific story.
- No negative space or weak contrast at small size.

## QA honesty

Automated checks can verify file integrity, dimensions, ratio and create inspection variants. They cannot reliably score originality, truth, hierarchy or aesthetics. If no human/model visual inspection occurred, report: `Visual review: NOT PERFORMED` and do not assign a final visual score.
