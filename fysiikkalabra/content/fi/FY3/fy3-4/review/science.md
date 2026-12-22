VERDICT: FAIL
CONTENT-HASH: 91b63e01183b460b

## Blocking
- **B** lesson.md:41–42 (figure water-column), with the derivation at :31 — the figure says "paine pohjalla p = G/A = ρgh" for an open tank under air. Everywhere else in the lesson p is the total pressure, p = p₀ + ρgh (formula, graph, sim, worked example), so the label is about 101 kPa too small. It is also the third misconception the lesson warns about. The condition, air pressure left out, is not stated in the figure or the paragraph. — Smallest fix, no figure change: add to the paragraph before the figure "Ilmanpaine jätetään tässä vielä pois." Alternatively relabel the figure "veden aiheuttama paine" (also its aria-label); the figure is teacher-approved, so that needs a new approval.

## Polish
- lesson.md:125 — "ilmaa normaalipaineessa": normaalipaine is 101,325 kPa, the surface pressure is 101 kPa. Taken literally, F = 1,76 kN, not 1,77 kN. — "ilmaa, jonka paine on sama kuin ilmanpaine pinnalla".
- lesson.md:73 — the formula section gives p = p₀ + ρgh without its conditions, which the worked example does state. — "Levossa olevassa nesteessä, jonka tiheys on vakio, …".
- lesson.md:75 and inquiry.json:347 — the formula p = p₀ + ρgh carries the name "hydrostaattinen paine" (MAFY name), while the text and Etsi virhe use that name for ρgh alone. "Ilmanpaine puuttuu" becomes defensible. — In the Etsi virhe prompt write "hydrostaattisen paineen ρgh".
- lesson.md:77, "Termi ρgh on hydrostaattinen paine eli ylipaine" — equal to the overpressure only when p₀ is the air pressure. — Add "kun pinnalla vaikuttaa ilmanpaine".

## Checked
- All numbers of lesson.md, inquiry.json and exit-ticket.json recomputed with own formulas: they agree, apart from the normaalipaine reading above.
- Worked example: 117 720 Pa, 218 720 Pa, 1765,8 N; symbols first, conversions and rounding right.
- Exp-3: the five exported pressures reproduced from the export function; fit 12,165 kPa/m and 101,3 kPa; limits 12,042 and 12,275 kPa/m found by a separate search; 1240 ± 12 kg/m³.
- Every choice task has one correct option; feedback physics and numbers right.
- Numeric answers 9,81, 0,757 and 890 and their listed mistakes right.
- Experiments 1–3 lock the right parameter; sim formulas give the quoted readings (150,1; 199,1; 222,6 kPa).
- Sim code: linear p(h), equal arrows from four sides, limits stated in the model box.
- Graph pressure-depth is to scale (101 → 199 kPa); brick contact areas about 1 : 3.
