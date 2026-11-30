VERDICT: PASS
CONTENT-HASH: 546aacc248044ff7

## Blocking

## Polish
- inquiry.json tarkistus-3 model — "the activity has dropped to zero" is true only in practice (N0·2^-1459 is not exactly zero) — write "practically zero" to match "practically all of its nuclei have decayed" in the same sentence.
- inquiry.json tarkistus-2 solution — "starts from the value A0 = 720 kBq" is read between grid lines 700 and 750 (labels only every 200 kBq), so the reading is approximate; the half-life reading (5.0 h, tolerance ±0.3 h) is not affected. Optionally say "about 720 kBq" or give A0 in the prompt.
- lesson-answers.py:913 — comment says 0,17750; the value is 0.17754 (as the worked example prints). Comment only.

## Checked
- Simulation physics: tau = -T½/ln2·ln u gives a constant hazard λ = ln2/T½, independent of age (memoryless); N counts tau > t; the dashed curve is N0(1/2)^(t/T½); the model box states the limits (one imaginary isotope, stable daughter, no detector, background or uncertainty; model values, not measurements).
- Experiments: ran the sim's own mulberry32 in node. koe-1 gives 1600, 792, 399, 208 (as in ennuste-1 and the conclusion); koe-2 gives 7, 12, 13, 7, 10 (0.35–0.65); koe-3 gives 792, 800, 783, 815, 805 (0.489–0.509). Each setup locks everything except the parameter it varies, and simState carries N and frac.
- Predictions: exactly one correct option in each. Every distractor's feedback names the right mechanism (decay is proportional to the remaining nuclei; nuclei decay independently; the size of the sample does not change T½).
- Worked example: 550 MBq·(1/2)^2.4938 = 97.6 MBq; the reasonableness check (69–138 MBq) and the significant figures are right.
- λ for Tc-99m: 3.20·10^-5 1/s, i.e. 32 decays per second per million nuclei. Etsi virhe: 4.33·10^10 (wrong formula) vs 6.24·10^10 (right), 31 % too small. Exactly one correct option; every distractor's feedback is right.
- Pa-234m fit, recomputed with my own least squares on the table: C = 0.010127 1/s, A = 376.6, B = 5.54, T½ = 68.45 s. Mistake values: 1/C = 98.7 s, fit without B = 71.8 s, literature value 69.5 s (−1.6 %).
- Ba-137m text and figure: C = 0.004564 gives T½ = 151.9 s, −0.8 % from 153.1 s, with B = 4.8. The figure's points and curve are drawn to scale (checked the pixel mapping).
- The Kaava graph is to scale (1/2, 1/4, 1/8 at 1–3 T½). Half-life table: values agree with NuDat to three significant figures, and the I-131 rounding is explained.
- tarkistus-1: P = 1/2 with no memory. tarkistus-3: half-life ratio ≈ 43 900, about 1459 Tc half-lives in a year, 97.7 % of the Cs left. Exit ticket: 1/8; without B the fitted half-life comes out too long (consistent with 71.8 > 68.4).
- Scope: the decay law, λ, A = λN and exponential fitting are all within FY8's central contents and scope notes. Definitions agree with the glossary.
