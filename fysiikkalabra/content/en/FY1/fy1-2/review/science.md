VERDICT: PASS
CONTENT-HASH: 4ca2f7457a813c43

## Blocking

## Polish
- inquiry.json:115 (simulaatio howto) — "with the mouse wheel" now works only after the picture has focus (sim.js wheel handler); before a click the wheel scrolls the page — write "with the mouse wheel after clicking the picture".
- inquiry.json:176 (koe-2 intro) — changing the date moves the probe but not the view, so "Centre of the view" keeps the old probe distance while the table records the new one — tell the student to read the Voyager 2 row, or to press the jump button again.
- inquiry.json:66 (ennuste-1, "About an hour") — 7.2 AU is called "a little less" than Saturn's 9.5 AU, although it is about a quarter less — write "less than".
- exit-ticket.json:8 — `500 µm` hides the two significant figures of `0.50 mm` — write `5.0·10^{2}\,\mu\text{m}`.
- assets/sims/fy1/fy1-2/sim.js:165 — at the Sun the slider title reads 10^{6.00} km while the readout says d = 0 km — show the title differently when nView < N_MIN.

## Checked
- Simulation diff: only the wheel handler's focus guard. In the browser (en page) the wheel does nothing without focus and moves the strip 40 px after a click. The test's added focus() matches this, and an assertion for the unfocused case was added; nothing physical was loosened.
- Simulation run: n = 9 gives 6.685 AU and 3336 s; 2030-01-01 gives 155.1 AU and 21.5 h; trip s = ct holds (232.0 s, 6.956·10^7 km).
- Voyager model recomputed: 142.2 AU and 19.7 h (2026-01-01), 142.6 AU (2026-02-15), all four table rows; the Sun's pull slows it by 0.08 km/s over 2018–2026 ("about 0.1").
- d0 = 119.0 AU (Burlaga et al. 2019) differs from the brief's 119.7 AU; accepted, the source is stated.
- Worked example 4.503·10^9 km, 4.17 h; 1 AU = 499 s = 8.32 min; transfer 3.236 AU/a; Mercury 3.22 min; their mistake values.
- Saturn 79 and 0.87 min; 1212 AU per light-week; 63 000 AU per light-year; Sun 401 px.
- Every choice has exactly one correct option; distractor feedback names the real error.
- Experiments isolate n or the date; simState supplies all measured keys.
- Theory: SI table, prefixes, significant figures, scale table, unit check and its limits; s = ct within FY1 scope.
- Figures: the pencil reads 0–12.0 cm; the conversion figure's numbers are right and it says it is not to scale.
