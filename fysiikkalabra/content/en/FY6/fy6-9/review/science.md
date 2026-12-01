VERDICT: PASS
CONTENT-HASH: 99e564128dd3d80c

## Blocking

## Polish
- inquiry.json `virhe`, third option feedback — "about 15 %": leaving out R_s gives 4.57 A against 4.0 A, which is +14 %. — Write "about 14 %".
- lesson.md:200 — the MAFY name "work done by an electric field" sits on the stored energy W = UQ. — Optionally add a clause that W is the work done on the charge Q during discharge.
- lesson.md:338 energy figure ("to scale") — the raster bands are 237, 208 and 23 px for 9.0, 7.6 and 1.1 Wh. They should be 200 and 29 px, so they are off by up to about 5 % but not misleading. — Make the band widths exact if the figure is redrawn.

## Checked
- I recomputed everything in one script with my own model (exponential charging, ∫E dq numerically). It matches lesson-answers.py and the text: 2.2 A; drops of 0.88, 0.22 and 3.40 V; 3.62 V; 9.0, 7.6, 1.12 and 0.28 Wh; 84 %. Experiment 1: 1.47, 0.99 and 0.66 A; 3.76, 4.01 and 4.17 V. Experiment 2: −0.88, −0.08, 0.32 and 1.12 A. Experiment 3: 2.01, 1.37 and 0.87 h; 8.8, 9.2 and 10 Wh; 86, 83 and 76 %.
- Worked example 2.0 A and 3.90 V, checked both ways. The other answers: 35 and 4.0 A; 1.68 with distinct mistakes; 6.0, 48 and 7.2 A; 9000 C; 19.3, 220, 37 and 45.6 Wh; ratio 3.24.
- The capacity and potential graphs are to scale by their SVG coordinates.
- Voltage-law signs, the direction of the charging current and U = E ± R_s I are the same in the theory, summary, glossary, checks and exit ticket.
- Neutrality, and energy rather than charge stored, are consistent in the theory, the misconception, the checks and the exit ticket.
- The constant-voltage model is stated as a model. Real Li-ion constant-current then constant-voltage charging is said in the theory, summary, sim box and model answer. The case without a diode is stated.
- Efficiency wording and "internal energy … transferred as heat" follow the guardrails.
- sim.js uses the lesson-answers.py model. simState gives every measured key. Each experiment locks all but its varied parameter. 4.0 h is longer than t_full at 4.4–5.0 V.
- Each prediction has exactly one correct option; every distractor's feedback is right and uses the model's numbers.
- The 1280 px capture shows U_ch and W_batt, matching the lesson.
