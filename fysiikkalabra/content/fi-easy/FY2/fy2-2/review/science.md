VERDICT: PASS
CONTENT-HASH: da3d02c509cc6c12

## Blocking
None.

## Polish
- lang/fi-easy.json:s_salama (shared with the other languages if they say the same) — the average flash is 1,0 GJ, but the stated range "noin 1–5 GJ" puts the average at its lowest value — give a range on both sides of the average, or say only that the energy varies a lot.
- exit-ticket.json:3 — "Kotitalous käyttää 50 MJ" gives no time; the day appears only in the question that follows — write "Kotitalous käyttää vuorokaudessa 50 MJ".

## Checked
- All lesson and inquiry numbers recomputed from the task data with own formulas: 340 kJ, 380 kJ, 600 kJ, ratio 160, 3,2, 66 MJ, 51 GJ, 7,3, 100, 2800; all agree.
- Prediction 2: 1361 W/m² × Earth's cross-section × 3600 s = 625 EJ, humankind 620 EJ (2023); the thousand-year option about 41 days; correct.
- Every choice item has exactly one right option; distractors are wrong and their feedback gives the right reason; the numeric mistakes match the errors they name.
- Worked example: energy conservation, symbolic first, conversion and rounding to 10 kJ justified, sum check real.
- Sim object energies recomputed (photon, .22 bullet, AA, phone, gas bottle, TNT, flight, U-235, Olkiluoto 3, Finland's electricity, tanker, M 9, Sun): all agree with the rounded values.
- Sim code: log scale, prefixes, and E_MJ / E_EJ right; koe-1 gives 10 and 32 MJ, koe-2 620 and 620 EJ; limits and estimates are stated.
- Sim change: only the button events (mousePressed to click); in the assertion file the simulated click changed and one assertion was added; none was removed and no expected value or tolerance changed. test_sims.py fy2-2 run: 43 assertions pass on the Finnish page; the fi-easy page passes the load and sweep.
- Figures: the scale figure's points are at the right powers of ten; the 200/600 kJ arrow widths measure 69:193 px with outlines (1:3 to scale).
- Scope: no E_k, E_p, work, power or efficiency formulas; "lämpöenergia" used as FY2 allows.
- Hash the same at the start and the end.
