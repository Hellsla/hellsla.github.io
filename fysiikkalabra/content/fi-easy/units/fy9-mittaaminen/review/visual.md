VERDICT: FAIL
CONTENT-HASH: 9f5e24e712b27716

## Blocking
- [Critical] sovella-390-13 (#31), task "Työ pinta-alasta", solution Sijoitus row — the chain shows red KaTeX source "\cdotpm" (`0,48 N\cdotpm`); the source has `\text{N·m}` (a "·" inside \text), which the layout pass breaks — broken notation in a model solution — write `0{,}48\,\text{N} \cdot \text{m}` (or `\text{N}\cdot\text{m}`) in inquiry.json (the solution of this task, line ~496) and the matching Finnish source; check the same `·` inside \text elsewhere (the feedback "\text{N·cm}" too).
- [Major] sovella-390-13 (#31), same task — the Vihje 3 chain `W = ½ (3,0 N + 9,0 N) · (0,120 m − …` and the first Sijoitus row are cut off at the right edge at 390 px; the key subtraction (0,120 m − 0,040 m) cannot be read — clipped formula in a hint and a solution — break the chain before the second factor, or put each factor on its own row (as the other tasks do).

## Polish
- [Minor] selita-390-6 (#15) — in the reading table the unit column "[y]/[x]" is squeezed and the middle column hyphenates a lot ("kyseisellä hetkellä: s(t)-ku-vaajasta") — widen the middle column or move the unit under the text.
- [Minor] selita-390-7 (#16) — two data tables (cm and m) stack with the same t column; a short caption or the "Alin rivi on laskettu sarake" sentence placed before them would help.
- [Minor] selita-390-2 (#11) — the last map card (s vs. t²) has its axis label "t²" touching the arrowhead.

## Checked
- Contact sheets 1–3; captures opened at full size: sovella-390-13, selita-390-1, -2, -6, -7, -8.
- Figures seen: the map (kartta, all seven cards), the tangent figure with Δt/Δs, the area figure (v–t, green triangle); opening illustration in the contact sheet (#2). Anatomia and linearisointi seen only in contact sheets #12–#14 (legible, units on axes, points distinct from line).
- Worked example (selita 390-7/8): order principle → formula → substitution → result → check reads well, units upright.
- 1280 captures and the s3/s6/s8 solution graphs not opened in full size.

## Scores
illustrations 4 · typography 2 · Finnish 4 · accessibility 3
