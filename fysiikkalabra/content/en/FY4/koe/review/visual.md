VERDICT: PASS
CONTENT-HASH: 968b3b4deebcf585

## Blocking
(none)

## Polish
- [Minor] tasks.json fy4-k5 d — "the forces the wagons exerted on each other during coupling with each other" is a literal carry-over and doubled — "Compare the changes in the speeds of the wagons, and the forces the wagons exerted on each other during coupling. Explain the difference with Newton's laws."
- [Minor] fy4-k6 d/e, "rise height" — unidiomatic English — "height of the rise" or "jump height", one term throughout.
- [Minor] solutions.md k7 b/c/d — 600 vs 603 vs 613 m/s^2 come from the Finnish original unchanged and are explained only in d; a half-sentence in b ("rounded, 603") would help. (for science: check the rounding story.)
- [Minor] Section headings "Yleisiä virheitä" and "Hyväksytään myös" stay Finnish in the English solutions.md. This is the structural key the build maps, as in the FY1 example, so it is not a defect if the page translates them.

## Checked
- Content was edited during the review (packet hash 67c6b9b62b932e59); I re-ran the maths comparison and checks on the new hash. Read the packet, tasks.json (all 7 tasks), solutions.md (all tasks) and figures.json of the translation.
- Compared tasks.json with the Finnish original key by key: same structure, points, answers and tolerances.
- Compared all 436 maths fragments of solutions.md with the Finnish after {,} to "."; only word subscripts differ (before/after, plate, peak) and one reordering of two fragments.
- English maths has the decimal point, \cdot and a colon for division; there is no ×, ÷ or plain-text quantity outside alt text. All 8 figure descriptions are translated and accurate, and figure colours follow the convention.
- practice.py check FY4/koe and check_i18n.py: 0 errors.
- Not opened: screenshots (the tool captures only Finnish). I judged the figures from the Finnish preview/FY4-koe.html labels (all LaTeX, no Finnish words) and from the English SVG source in solutions.md.
- Delta (88.4b): solutions.md k6 b "0.33" -> "0.34" with $\,\text{s}$ unchanged; diff is that one line only. Consistent with the table (1100 N at 0.30 s, 600 N at 0.35 s; 687 N crossed at 0.341 s); no other mention or figure contradicts it. practice.py check FY4/koe: OK.

## Scores
illustrations 4 · typography 5 · Finnish (English) 4 · accessibility 4
