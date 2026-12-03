VERDICT: PASS
CONTENT-HASH: 99e564128dd3d80c

## Blocking

## Polish
- content/en/FY6/fy6-9/inquiry.json:331 — the transfer task's unit is the Finnish word "kertaa" on the English page (Minor, translation) — "times", as the en exercise sets of fy6-4, fy6-11 and fy6-15 already use.
- content/en/FY6/fy6-9/inquiry.json:320 — "about $15\,\%$": leaving out R_s gives 4.57 A against 4.00 A, which is 14 % (the Finnish source has the same number) (Minor, A-type number but harmless) — "about $14\,\%$" in both languages.
- assets/sims/fy6/fy6-9/sim.js:50 — while the cell discharges into the charger (U_ch < E, free play), the readout shows "Efficiency η = 0 %". Efficiency is undefined there, so 0 % reads like a measured value (Minor) — hide the efficiency row or show "–" when W_ch ≤ 0. The experiments are not affected: koe-2 is locked at t = 0.
- content/en/FY6/fy6-9/lesson.md:103 — the battery energy W = UQ carries the MAFY name "work done by an electric field". The physics is right (the field's work on Q across U), but a student may not see why a stored energy has that name (Minor) — the Finnish uses the same MAFY name, so at most add half a sentence that links them.

## Checked
- Recomputed every lesson and inquiry number in one script with my own Euler integration of the sim model (E = 3.40 V + 0.40 V/Ah · q, R_s = 0.10 Ω): koe-1 I, E and charge level at 0.5, 1.0 and 1.5 h; koe-2 −0.88, −0.08, 0.32 and 1.12 A; koe-3 t_full, W_ch and η; the full charge 9.0, 7.6, 1.12 and 0.28 Wh, 84 %. All agree with lesson-answers.py and the sim's closed form.
- Worked example (2.0 A, 3.90 V, the 16.8 A check), Find the error (4.0 A), transfer (1.68; mistakes 2.5, 2.40 and 1.75), check 2 (6.0 A; 48 A and 7.2 A), the retrieval item, the exit ticket (9000 C) and the stop-and-think boxes: correct, and the rounding reasons hold.
- The potential graph and the capacity graph are drawn to scale (4.5, 3.62 and 3.40 V; 0.50 A × 4 h). The energy-flow numbers sum to 9.0 Wh. The cell caption: 222 Wh ≈ 220 Wh.
- Each prediction has exactly one correct option, and every distractor's feedback cites the right model values. Experiments 1–3 change one variable and lock the rest, and simState provides I, E, soc, tFull, Wlat and eta.
- The battery is neutral and stores chemical energy, not charge. The current direction is the same in the text, the figures and the sim. CC–CV charging is named as the real mechanism and the linear E(q) model as a simplification (sim boxes, conclusion, summary).
- Energy-into-heat guardrail: every loss "becomes internal energy … transferred to the surroundings as heat" (text, figure, tarkistus-3, conclusion). The efficiency-limit wording follows the guardrail.
- Translation against fi: every number in inquiry.json and exit-ticket.json matches, and lesson.md has no change of meaning. The sim takes U_ch, W_ch and W_batt from lang/en.json.
- Hash read at the start and at the end: no change.

## Scores
- Dimension 1 (physical correctness): 5 — no errors or missing conditions; the model's limits are stated where it is used.
- Dimension 6, physics (consistency): 5 — theory, summary, sim boxes, feedback and exit ticket say the same; the fi and en numbers match.
- Severities: all four findings are Minor (none A/B blocking).
