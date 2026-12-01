VERDICT: FAIL
CONTENT-HASH: 7bfac92870b65911

## Blocking
- lesson.md:55, lesson.md:58–60, lesson.md:188, inquiry.json:543 (check-3 criterion), inquiry.json:547 (check-3 model) — B (unstated condition, causality): the rule "kun koko ja nopeus ovat samat" is then applied to the feather and the hammer, which are not the same size. "Höyhenen massa on pieni, joten …" and line 188's bare "hidastaa kevyttä kappaletta enemmän kuin raskasta" teach that light things fall slower in air. A pebble is light too and falls like the hammer. The feather is slow because its mass is small relative to its size (surface). — Fix: "höyhenellä on suuri pinta ja pieni massa, joten ilmanvastus hidastaa sitä paljon enemmän kuin vasaraa" in each place; add "samankokoisista" at line 188.

## Polish
- inquiry.json `data` solution — name the basis of "noin $0{,}1\,\text{m/s}^2$": a residual of about 0,04 m/s over 0,5 s.

## Checked
- All numbers recomputed in one script. Pysähdy 39,2 and 25 m/s. Example 15 m/s and 53 km/h. Kertaus 1,1 m/s (consistent with ½·1,62·1,3² = 1,37 m) and its distractors. Exp-1 9,81 and its mistakes. Data 9,8 (residuals ≤ 0,043 m/s). Siirto 11 m/s and check-2 3,06 s, with their mistakes. Exit ticket 4,9 m/s, 29 m/s and 6,06. All match lesson-answers.py.
- Sim drag: K = 8,86·10⁻³ kg/m, v = v_T·tanh(gt/v_T). At 4,0 s: 0,1 kg gives 10,5 m/s, 10 kg gives 37,5 m/s. These match the johtopäätös model answer and exp-3's correct option. In the vacuum, v = gt for every mass.
- Each experiment varies one parameter with the others locked (exp-1 t; exp-2 and exp-3 mB). The slider steps reach the suggested values, and simState gives vA and vB.
- Every choice item has exactly one correct option, and the distractors' feedback is right.
- Figures are to scale: distances 0 / 4,9 / 19,6 / 44,1 m with gaps 4,9 / 14,7 / 24,5 m; vt-graph slope 9,81; the data graph's points and fit through the origin.
- v = gt is derived from Δv = aΔt with its conditions (no air, from rest). Scope stays FY1: forces are deferred. The Apollo 15 facts are right.
