VERDICT: PASS
CONTENT-HASH: aa6e6226210f0f4a

## Blocking
None.

## Polish
- content/fi-easy/FY6/fy6-12/inquiry.json:108 — the energy bars' full scale is 2U, so 500 eV at 500 V and 1000 eV at 1000 V are equally tall. Not a scientific error: each bar carries its value, both bars of a run share one scale and zero, and U is locked in both experiments — the howto could say that bars from different voltages cannot be compared.
- assets/sims/fy6/fy6-12/sim.js:17 — the number of field lines (four, two on a phone) does not follow E. Not a scientific error: a line count is a drawing choice, no text says it shows the strength, and E is given as a number — it would support experiment 1 if it did.

## Checked
- Previous Blocking fixed: the drawn blue arrow is 44·v/v(arrival) units, never shrinks and is never clipped; the howto says runs cannot be compared.
- Full sweep driven on the Finnish page (sim.js is shared): every gap (17) × voltage (19) × particle (3), 969 runs at 1280 px and 969 at 390 px. On this language's page only d = 10 cm with U = 100, 500, 1000 V, three particles, both widths: same results.
- Measured from the canvas drawing: force, velocity and field arrows (direction, ends, inside the picture), particle place against the potential lines, label overlaps: no fault.
- Force arrow: one length per width; the howto says it shows only direction.
- Energy bars, with sign and zero line: d = 2, 5 cm at 1280 px and 5, 10 cm at 390 px, all voltages and particles: right.
- y, v, E_k and constant E_k + E_p match my own formulas in every state read.
- Answers, mistakes and estimates recomputed: 4.806·10⁻¹⁶ J, 3.25·10⁷ m/s, 42.0 km/s, 300 eV, −50 eV; experiments 161.6/323.2/646.3 ns, 309/13 262/220 km/s.
- Text, inquiry and exit ticket read in this language: laws, conditions, signs, options and feedback correct; figures 2–5 viewed at 390 px.
- Changed test: the force assertion is kept, a velocity-arrow one added; tests not rerun.
- Not checked: slow and normal speed settings, other widths, exercise set.
