VERDICT: PASS
CONTENT-HASH: 94f5035d13fe705d

## Blocking
- none (no Critical or Major defect found)

## Polish
- [Minor] content/fi-easy/FY1/fy1-6/inquiry.json:339 (activity `data`, solution "Vastaus") — the solution says the points lie "noin 0,1 m/s" off the line, so the slope is uncertain by "noin 0,2 m/s²". Evidence: the five tabulated points lie at most 0,043 m/s from v = 9,81·t (residuals +0,02; +0,04; −0,04; −0,02; 0,00), and that much comes from rounding to 0,1 m/s alone. This is not wrong physics, but the estimate is about 2,5 times too large. Fix: "poikkeavat suorasta enintään noin 0,05 m/s … epävarmuus karkeasti noin 0,1 m/s²", or drop the number.

## Checked
- I recomputed every lesson and inquiry number in one script with my own formulas, and all agree: kertaus 1,08 (distractors 1,82 / 0,929 / 2,7); 39,2; 24,6 → 25; exp-1 9,81 (9,80 from the 1-decimal readout); data slope 9,78 (through the origin) and 9,8 read off the line; siirto 11,1 (distractors 22,2 / 3,7 / 29,4); check-2 3,058 s (distractors 11,0 / 30 / 0,327); example 14,715 m/s and 52,97 km/h; exit ticket 4,86 m/s and ratio 6,06.
- Apollo 15 data are consistent: ½·1,62·1,3² = 1,37 m ≈ 1,4 m.
- Simulation: vacuum v = gt and ½gt². In air, quadratic drag with K = ½·1,2·0,47·π·0,10², exact v = v_T·tanh(gt/v_T). At 4,0 s the model gives 10,51 / 27,53 / 37,52 m/s for 0,1 / 1 / 10 kg. These match the conclusion's model answer (10,5 and 37,5) and the exp-3 capture (27,5). The model box names the limits: equal size, 0,20 m, no wind or spin.
- Experiments: exp-1 varies t with air and both masses locked; exp-2 and exp-3 vary m_B with t, m_A and environment locked; the equal size isolates mass in air. simState has vA and vB; slider steps (0,5 s and 0,1 kg) reach every example value.
- vt-graph (labelled "mittakaavassa"): the pixels for 9,81 / 19,6 / 29,4 / 39,2 m/s match the axes to 0,5 px, and the line's slope is 9,81. free-fall: 0; 4,9; 19,6; 44,1 m are evenly scaled at 8,6 px/m. same-fall: the positions are in the ratio 0,25 = 4,9/19,6.
- Every choice item (pr-matka, pred-1, pred-2, exp-2, exp-3, virhe, check-1, check-c2) has exactly one correct option, and each distractor's feedback names the real error.
- Conditions are stated where used: "kun ilmanvastusta ei ole" and "levosta"; Δv = gΔt applies when the body does not start from rest. Mass independence is a result of the experiment, with the cause deferred to the chapter on forces (scope kept).
- Causality: air, not mass as such, makes the difference; the conclusion says the numbers of experiments 1 and 2 are model values that repeat the formula and do not prove it.
- Data activity: the fitted line goes through the origin because time is counted from the release, and the slope is read from the fitted line, not from raw points (guardrails).

## Scores
- 1 Physics and mathematical correctness: 5. Every number reproduced, models and conditions stated, the simulation implements the stated model.
- 6 Experimental reasoning (physics part): 4. Controlled variables are isolated and model values are named as such; one overstated uncertainty estimate (Minor).
