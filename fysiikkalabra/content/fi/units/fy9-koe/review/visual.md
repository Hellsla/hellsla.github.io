VERDICT: PASS
CONTENT-HASH: df0c81bb4f76cd0b

## Blocking
(none)

## Polish
- [Minor] steps figure at 390 px — the grey right-hand captions in the seven cards are small — acceptable, but a slightly larger caption type would help on a phone.
- [Minor] "5,0 m:n korkeudelta" (Miksi pelkkä luku ei riitä) — the case ending after a LaTeX number is fine, but a thin space before "m" is already in place; no change needed beyond checking consistency across the page.
- [Minor] pie figure — FY5 (#a5d8ff) and FY7 (#a9d1f0) are almost the same pale blue; they are not adjacent and each slice is labelled, so colour is never the carrier, but a slightly different tint would help — optional.
- [Minor] note under the pie — the bold lead sentence looks like a heading at 390 px just above the next ### heading — acceptable, the wording is approved.

## Checked
- Opened fi-jalkeen-390.png and fi-jalkeen-1280.png (docs/audits/44-6/); also fi, en, fi-easy at both widths compared with each other.
- Pie: eight slices clockwise, labels "FY n p %" in LaTeX on leader lines, left/right columns, no overlap among FY8/FY1/FY2 (pushed 32 units apart), nothing clipped, leader lines clear of slices, muted grey lines readable, dark outlines give slice contrast, transparent background (sits on the white figure card like neighbours).
- Figure code read (figures.py pie, SVG in unit.md): thin space in `\,\%`, labels via fig-tex foreignObject, aria-label matches the facts, percents 3·6·15·16·17·14·15·16 match the data.
- Heading, intro paragraph (about 40 words) and note read; language of the block judged for fi; no mistranslation or inconsistency found. Preview build not rendered; relied on the six captures.
