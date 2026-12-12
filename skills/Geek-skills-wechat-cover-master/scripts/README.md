# Production scripts

## poster_compose.py
Creates a deliberate typography layer and integrates it with a supplied image. It is not intended to create an arbitrary background and slap plain text on top. Use the selected title behavior and integration mode from the art direction record.

Example:

```bash
python scripts/poster_compose.py \
  --input hero.png --title '终于上岸' --subtitle 'Google 账号地区：中国 → 日本' \
  --label '6 步实操复盘' --style dark-gold --type-mode monumental \
  --relation shared-light --output final-cover.png --font /path/to/chinese-font.otf
```

Type modes: `monumental`, `editorial`, `compressed`, `expanded`, `outline`.
Relations: `shared-light`, `occlusion-safe`, `negative-space`, `path-accent`.

## qa_cover.py
Retained from V2 for file/dimension/preview checks. It does not score aesthetic quality.
