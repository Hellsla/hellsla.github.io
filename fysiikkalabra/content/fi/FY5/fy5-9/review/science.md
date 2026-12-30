VERDICT: PASS
CONTENT-HASH: 8c1023ece666bb68

## Blocking

## Polish
- inquiry.json:103 — the pendulum's orange arrow is the total acceleration (tangential and normal), so at the lowest point it points up along the string, while `calc` names only the tangential acceleration and the theory says the acceleration is zero at equilibrium (spring) — add to `howto`: "heilurilla oranssi nuoli on kokonaiskiihtyvyys, jossa on mukana myös normaalikiihtyvyys".
- lesson.md:70 and inquiry.json:104 — T = 2π√(m/k) assumes a spring much lighter than the body; the pendulum's massless string is stated, the spring's mass only in the optional open task — add "jousen massa on pieni kappaleen massaan verrattuna".
- lesson.md:136 — the sum "liike-energia + jousen potentiaalienergia" with x from equilibrium fits the horizontal spring; the hanging spring was treated just before — add "vaakasuoralla alustalla".
- inquiry.json:434 — equally long chains give the same pendulum length only if the riders' centres of mass are equally far from the pivot (l is defined that way) — add "ja painopisteet ovat yhtä kaukana kiinnityskohdasta".

## Checked
- All values of lesson-answers.py recomputed with my own formulas (elliptic integral by quadrature for large angles): no differences.
- Worked example 24,67 N/m; g = 9,830 (9,64–10,03) m/s²; astronaut 73,76 kg; graph 61,69 N/m; every listed mistake value.
- Large-angle ratios 1,002, 1,008, 1,031 and 1,073 are right; the small-angle limit is stated with the formula.
- Simulation run at 1280 px in eight settings: T, v_max and E agree with theory; E_k + E_p stays within 0,01 % of E; the count n agrees with t/T.
- The period comes from the integrated motion, not from the formula; the model's limits are said in its boxes.
- Experiments 1–5: each locks everything relevant except the varied parameter; values lie within the slider ranges.
- Spring force in the simulation acts at the block's face, towards x = 0 both when stretched and compressed.
- Pendulum figure: only G and S as forces, S = G_n at the extreme position, components dashed and to scale; the spring and energy figures are right.
- Derivations (circular motion, hanging spring, small-angle pendulum) and the damping text are correct.
- Each choice has one correct option; feedback, model answers, summary and exit ticket agree with the theory.
