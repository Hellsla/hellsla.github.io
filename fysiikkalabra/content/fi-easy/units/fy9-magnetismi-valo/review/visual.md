VERDICT: PASS
CONTENT-HASH: 931bf3afcaeb43b5

## Blocking
(none)

## Polish
- [Minor] figure `siirto` (390 px capture) — the current value `I ≈ 174 A` / `2,0 A` is drawn in the momentum violet (`#7048e8`), a colour reserved for momentum in FY4 — draw the current in ink or muted grey.
- [Minor] Sovella task "Magneetti neljässä putkessa", Järkevyys block (1280) — the Alumiiniputki chain `0,0120 kg·9,81 m/s²·1,00 m / 3,4 s` is set as one tiny fraction and starts with a bare numeric expression, so it is hard to read — start the row with `P =` and break the fraction (`\tfrac` inside `\tfrac` is too small).
- [Minor] figure `rajakulma` (390 px) — the critical ray, the pale pink partial ray and the arcs crowd the interface point, and the `α_r` label sits close to a ray — move the label a little left and drop the pale ray if it adds nothing.
- [Minor] Teacher notes (#70–#72, 390 px) — quantities in the time plan such as "noin 6 min" and "15 pistettä" look like plain text, not maths — set number plus unit in LaTeX when the notes are next edited (untouched text, so Minor).
- [Minor] `Ydinajatus`, Finnish — "Kohdistaa tarkoittaa, että voima vaikuttaa niihin" explains a common verb while the harder "magneettivuo" is only explained afterwards — consider explaining magneettivuo at its first use instead.

## Checked
- Opened: intro-390, intro-1280, selita-390 parts 1–5, 7, 8 (kartta, siirto, ympyra, rajakulma, derivations, kaavat boxes), selita-1280-6, tutki-1280-1/2/3, sovella-1280-1/3/6/9, exercises-1280, contact-3, 5 and 6 (tarkista, teacher notes, layouts).
- No separate `fig-N-390` captures exist, so I judged the figures in the stage captures. `ympyra` checked by the cross-product rule: force, velocity and field directions are consistent, and force red and velocity blue match the project convention.
- Graphs `s3-B` and `s3-lin` are in the exercise solutions, which the captures do not show. I rendered them separately at 390 px but without KaTeX typesetting, so only the geometry (points distinct from the dashed fit, axes, no clipping) was seen. Label widths were read from the source and fit inside the viewBox.
- Not opened: sim captures (the unit has no simulation), the hint and feedback open states of the ennusta captures.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
