VERDICT: PASS
CONTENT-HASH: 6a31457270b02d57

## Blocking
(none)

## Polish
- [Minor] Command-word table (selita-1280-5/-6) — the Word column breaks short words mid-word ("calcu-late", "esti-mate", "com-pare", "dis-cuss") even at 1280 px — hard to scan — shared table component: a minimum width for the first column or no hyphenation of words under about 12 letters.
- [Minor] Graph `graph` — data and fit end at 6 s, the axis runs to 7 s, and "invented example values" is only in the aria-label — add a short visible "example data" note.
- [Minor] "A straight line is fitting when the points lie near a line" — "fitting" reads oddly — "suitable" / "appropriate".
- [Minor] Answer A in "Why a bare number is not enough" has no units on purpose; a reader may take it as a slip — optionally flag it in the text.
- [Minor] sovella/solutions.md figure `fy9-koe-s2-graph` sits only in a closed solution and was not captured; check it when the exercise set is reviewed.
- [Minor] pie figure — FY5 (#a5d8ff) and FY7 (#a9d1f0) are almost the same pale blue; they are not adjacent and each slice is labelled, so colour is never the carrier, but a slightly different tint would help — optional.
- [Minor] note under the pie — the bold lead sentence looks like a heading at 390 px just above the next ### heading — acceptable, the wording is approved.

## Checked
- Opened en-jalkeen-390.png and en-jalkeen-1280.png (docs/audits/44-6/); also fi, en, fi-easy at both widths compared with each other.
- Pie: eight slices clockwise, labels "FY n p %" in LaTeX on leader lines, left/right columns, no overlap among FY8/FY1/FY2 (pushed 32 units apart), nothing clipped, leader lines clear of slices, muted grey lines readable, dark outlines give slice contrast, transparent background (sits on the white figure card like neighbours).
- Figure code read (figures.py pie, SVG in unit.md): thin space in `\,\%`, labels via fig-tex foreignObject, aria-label matches the facts, percents 3·6·15·16·17·14·15·16 match the data.
- Heading, intro paragraph (about 40 words) and note read; language of the block judged for en; no mistranslation or inconsistency found. Preview build not rendered; relied on the six captures.
