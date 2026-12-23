VERDICT: FAIL
CONTENT-HASH: 7344e92dd886ac4c

## Blocking
- [Major] content/en/FY7/fy7-8/inquiry.json, experiment koe-1 (exp-koe-1-390-1, lab-1280) — the Initial state box reads "view = linja" while the select says "power line". — A raw internal Finnish value on the English page; the student cannot match it to any control. — Add to that experiment `"values": {"nakyma": {"linja": "power line"}}` (scripts/inquiry.py reads it), then check that the box reads "view: power line".

## Polish
- [Minor] sim-1280, both views — the View select sits below the sliders it swaps — place it first.
- [Minor] inquiry.json howto — "In the transformer you adjust the turns of the coils" — "In the transformer view you adjust the numbers of turns of the coils and the load resistance."; move the two View sentences to the start.

## Checked
- Opened: exp-koe-1-390-1, sim-390, lab-1280, theory-1280-1, -2, -3, fig-2-390, fig-3-390, fig-5-390.
- Own captures of the transformer view from preview/en/fy7-8.html at 390 and 1280 (default values): labels, readout with decimal points, controls; no page errors.
- Model answer and howto wording read in the diff. Figures, formulas and layout intact.

## Scores
illustrations 4 · typography 5 · Finnish 3 · accessibility 4
