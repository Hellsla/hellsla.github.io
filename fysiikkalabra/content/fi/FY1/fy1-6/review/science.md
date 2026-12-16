VERDICT: PASS
CONTENT-HASH: bfd8edee0198af73

## Blocking

## Polish
- assets/sims/fy1/fy1-6/sim.js:1027 — at t = 4 s in vacuum the ball is at SY(78,5 m) ≈ 340 px and the arrow (v · 1,4 px ≈ 55 px) reaches about 395 px, below the ground line (360 px). This is a drawing issue, not a physics one. Fix: cap the arrow at the ground or scale it by the free height.
- exit-ticket.json:3 — the Earth value is rounded to 29 m/s (two figures from 3,0 s) but the ratio is given as 6,06. Both can be justified (the ratio uses only the two g values). Fix: optionally add "(kolme numeroa, koska g-arvot)" or give 6,1.

## Checked
- Numbers recomputed in one script with my own formulas, all matching lesson-answers.py and the texts: the retrieval task 1,4/1,3 = 1,08 m/s (distractors 1,82, 0,93 and 2,7); exp-1 9,81 m/s² (9,8 from table values rounded to one decimal, inside the tolerance); data slope 9,8 m/s²; siirto 11,1 m/s; check-2 3,058 s; worked example 14,715 m/s = 52,97 km/h; exit ticket 4,86 m/s, 29,4 m/s and 6,06. The data also hold up: the Moon fall ½·1,62·1,3² = 1,37 m fits 1,4 m, and the "Mittaukset… enintään 0,04 m/s" deviation claim is right.
- Air model in sim.js: K = ½·1,2·0,47·π·0,10² = 8,86·10⁻³ kg/m; v = v_T tanh(gt/v_T) and s = (v_T²/g) ln cosh(gt/v_T) are the exact solutions of dv/dt = g − (K/m)v². Model-answer values at 4 s, 10,5 m/s (0,1 kg) and 37,5 m/s (10 kg), are reproduced.
- Experiment setups isolate their varied parameter. Exp-1 holds air and both masses fixed and varies t (slider step 0,5 s gives exact rows). Exp-2 and exp-3 hold the environment, t and m_A fixed and vary m_B. simState exposes vA and vB at those values; the exp-3 capture shows 27,5 m/s at 1 kg, which matches.
- Predictions: exactly one option is correct in each of pred-1, pred-2, exp-2, exp-3, virhe, check-1 and check-c2, and the distractors' feedback is right.
- Free-fall figure: the drops 4,9, 19,6 and 44,1 m and the gaps 4,9, 14,7 and 24,5 m are right, and the positions are to scale on the ruler (checked in the capture). In the (t,v) graph the points and the line are within 0,5 px of v = 9,81t. In the same-fall figure the 1 s : 2 s distance ratio is ≈ 4.
- The data SVG's fitted line has slope 9,81 m/s², and the reading 4,9 m/s at 0,5 s is right. Through-origin least squares on the data gives 9,78 m/s².
- Conditions: v = gt (no air, starting from rest) and Δv = gΔt (constant acceleration) are stated at the point of use. The air-drag mechanism ("less mass at the same size and speed → slowed more") is correct. The sim's "Mallin oletukset" box lists the simplifications (buoyancy, wind and spin neglected).
- Scope: stays within FY1 (v = gt as a linear model). Forces are deferred explicitly, and ½gt² appears only as figure values.
- Apollo 15 (1971, David Scott, hammer and falcon feather) is correct. The Moon value 1,62 m/s² matches MAFY.
- Consistency: the theory, summary, Yleinen virhekäsitys, check-3 model answer, johtopäätös and sim boxes make the same claims. The model values are labelled as model values.
