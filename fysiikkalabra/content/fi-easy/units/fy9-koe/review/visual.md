VERDICT: PASS
CONTENT-HASH: 8f14c57c2ec72c85

## Blocking
(none)

## Polish
- [Minor] unit.md steps figure (`steps`, fig-390 in selita-390-4) — the grey serif captions on the right ("suureet yksiköineen" …) shrink to about 8–9 px at 390 px — enlarge them or drop them on a phone; the step names themselves are legible.
- [Minor] unit.md graph (`graph`, selita-390-9) — "illustrative values" is said only in the aria-label, not visibly — add a short visible source line or caption "Esimerkkiarvoja".
- [Minor] "Tehtäväsanat" table at 390 px (selita-390-8) — three narrow columns break words several times (perus-/tele, ku-/vaajas-ta) and are cramped — let the example column take two lines or stack the rows on a phone (shared table component).
- [Minor] selita-1280-3 — a tall empty gap above "Tämän kirjan mallivastauksissa…" beside the steps figure — place the figure after that paragraph or beside it with matching height.
- [Minor] Bold lead of "Täydellinen ratkaisu" is a 4-sentence bold block — keep bold to the key sentence "Pelkkä lopputulos ei riitä."
- [Minor] pie figure — FY5 (#a5d8ff) and FY7 (#a9d1f0) are almost the same pale blue; they are not adjacent and each slice is labelled, so colour is never the carrier, but a slightly different tint would help — optional.
- [Minor] note under the pie — the bold lead sentence looks like a heading at 390 px just above the next ### heading — acceptable, the wording is approved.
- [Minor] fi-easy 1280 px — taller gap between the intro paragraph and the note than in fi/en — likely the figure row height; optional.

## Checked
- Opened fi-easy-jalkeen-390.png and fi-easy-jalkeen-1280.png (docs/audits/44-6/); also fi, en, fi-easy at both widths compared with each other.
- Pie: eight slices clockwise, labels "FY n p %" in LaTeX on leader lines, left/right columns, no overlap among FY8/FY1/FY2 (pushed 32 units apart), nothing clipped, leader lines clear of slices, muted grey lines readable, dark outlines give slice contrast, transparent background (sits on the white figure card like neighbours).
- Figure code read (figures.py pie, SVG in unit.md): thin space in `\,\%`, labels via fig-tex foreignObject, aria-label matches the facts, percents 3·6·15·16·17·14·15·16 match the data.
- Heading, intro paragraph (about 40 words) and note read; language of the block judged for fi-easy; no mistranslation or inconsistency found. Preview build not rendered; relied on the six captures.
