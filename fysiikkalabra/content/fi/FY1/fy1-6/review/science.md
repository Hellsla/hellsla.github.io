VERDICT: PASS
CONTENT-HASH: c0d328d3677b6aa2

## Blocking

## Polish
- inquiry.json check-1 — the distractor "Laskeva suora, koska kappale putoaa alaspäin" would be right if upward were positive; the lesson defines $v$ as "nopeus alaspäin" (lesson.md:176), but the prompt does not say so — consider "kun nopeus mitataan alaspäin" in the prompt (C at FY1 level, no vectors).
- inquiry.json data, solution — the drawn line has slope 9,81 m/s²; a least-squares line through the origin gives 9,78 m/s². Both read as 9,8 m/s², so nothing to fix; just note "sovitettu" means fitted by eye.

## Checked
- One script recomputed every number: exp-1 9,81; data 9,8 (residuals ≤ 0,044 m/s, matching "noin 0,04"); siirto 11,1 (mistakes 29,4, 22,2, 3,7); check-2 3,058 s (mistakes 11,0, 30, 0,327); example 14,715 m/s = 52,97 km/h; exit ticket 4,86 → 4,9 m/s, 29 m/s, ratio 6,06; retrieval 1,077 m/s (distractors 1,82, 0,93, 2,7). lesson-answers.py agrees.
- Retrieval data are physically consistent: on the Moon a 1,4 m drop takes 1,31 s.
- Sim drag model: K = ½·1,2·0,47·π·0,10², v = v_T tanh(gt/v_T), distance (v_T²/g) ln cosh. At 4,0 s: 0,1 kg → 10,5 m/s, 10 kg → 37,5 m/s, the same as the johtopäätös model answer. In a vacuum v = gt for every mass.
- Experiments: exp-1 locks ilma/mA/mB and varies t; exp-2 and exp-3 lock ilma/t/mA and vary mB; the slider steps reach every initial value; simState carries vA and vB. The readout's 0,1 m/s rounding still gives 9,8 for any pair of rows.
- Predictions: exactly one correct option each, and every distractor's feedback names the evidence. The same holds for exp-2/exp-3 questions, virhe, check-1 and check-c2.
- Figures: the vt-graph points (9,81; 19,6; 29,4; 39,2) and the line slope are to scale. In the free-fall figure the balls sit at 0/4,9/19,6/44,1 m on the ruler and the arrows grow in nearly equal steps. The data figure's line has slope 9,81.
- Causality: mass matters in air only through drag (same size, same speed, larger effect on the smaller mass). It is stated the same way in the theory, the summary, the misconception box, the pysähdy item, the exp-3 feedback and the check-3 model answer.
- Conditions: v = gt is stated with "no air resistance, starts from rest"; Δv = gΔt is stated for a downward-moving body. The sim's model box gives the size, the drag and the neglected buoyancy/rotation, and calls the values model values.
- Scope: stays at v = gt as a linear model. The ½gt² distances appear only as figure numbers, with no formula.
- Worked example: seven stages, symbolic first, conversion done from the unrounded value, two significant figures justified, a real check.
