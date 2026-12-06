VERDICT: PASS
CONTENT-HASH: a22167b01512b184
Translation review, round 1 (fi-easy): the new task fy9-harjoituskoe-s11 and the changed counts in unit.md, unit.json and teacher.md, compared against the Finnish original (PASS e566f8d01939bc1e).

## Blocking
- (none)

## Polish
- s11 c question: "rengossa" is a typo for "renkaassa". It is also in fi.
- s11 d model answer: the same point as in the Finnish report. "Jos renkaan oma kenttä pitäisi kokonaisvuon vakiona, virran syy katoaisi" holds because the ring has resistance. One clause naming it would help (C).

## Checked
- I recomputed everything in my own script. $A = 3{,}14\cdot10^{-4}$ m², $B_0 = 18{,}998$ mT ≈ 19 mT (tasks.json 19.0, answers.py 18,998). $R = 1{,}665$ mΩ, $e_0' = 1{,}875$ mV, $e_\text{eff} = 1{,}326$ mV, $P = 1{,}056$ mW (tasks.json 1.06 ± 6 %). $I_\text{eff} = 0{,}80$ A. With $R = 1{,}7$ mΩ, $P = 1{,}03$ mW (accepted). The peak-voltage mistake gives 2,11 mW ("kaksinkertainen"). $B_0$ is 380 times the Earth's field, so "noin 400" is right.
- The task text's data match fi: 400 kierrosta, 2,0 cm, 50 Hz, 0,75 V, 1,0 mm², 2,65·10⁻⁸ Ω·m, vaakasuorat tasot, pystysuora kenttä, oma kenttä jätetään huomiotta. Splitting the sentences changed no condition.
- b: $T = 20$ ms, $e = -NA\,\Delta B/\Delta t = -0{,}75\,\text{V}\cdot\cos(2\pi ft)$, the shift of a quarter period (5 ms), negative while B grows, and the sign freedom. The fi-easy alt text of the shared figure says the same (−0,75 V at t = 0, zeros at 5/15/25/35 ms).
- d: Lenz, the ring's own field points down, the current is myötäpäivään seen from above, it reverses when B falls, and the energy comes from the supply. The mistake line ("vastustaa muutosta, ei kenttää") agrees with fi.
- Rubric: a 3, b 4, c 4, d 4, so 15 p. The criterion points and the answers/tolerances are identical to fi. Skills are fy7-5, fy7-6, fy7-7 and fy6-6. The source note says the numbers are not measurements.
- Counts: unit.md, unit.json and teacher.md say 12 tehtävää, vastaat seitsemään, Osa II 4 kahdeksasta, 20 + 60 + 40 = 120 p, as in fi. practice.py check gives 11 tasks and 180 p.
- The unit hash is the same at the start and the end.
