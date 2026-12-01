VERDICT: FAIL
CONTENT-HASH: f61a9711aa23165b

## Blocking
1. **A (assessment, internal consistency): s7 d, rubric criterion 1** (`sovella/tasks.json`, `tasks[6].parts[3].criteria[0].text`). The new `$W_\text{k}$` has a single backslash in the JSON. `\t` parses as a TAB, so KaTeX gets `W_<TAB>ext{k}` and shows a broken symbol. This is the only control character in the unit's JSON; the version that passed had `$W$`. In the same sentence the formula is still `$W = Q_1 - Q_2$`, but the solution (d, Periaate) and hint 2 say $W_\text{k} = Q_1 - Q_2$. Fix: write `$W_\\text{k}$` and make it `$W_\text{k} = Q_1 - Q_2$` (escaped the same way).

## Polish
1. lt-6, correct option's feedback: "$W = Q_1 - Q_2 < Q_1$". The theory now says $W$ is the work done on the gas ($W = -W_\text{k}$). Use $W_\text{k}$ here, as in the pysähdy box and the derivation.
2. Kaava, after `W = p\Delta V`: $\Delta V$ is defined as a magnitude, yet "puristettaessa kaasun tekemä työ on negatiivinen". Correct, but add that $W_\text{k}$ is negative because $\Delta V$ then has a sign. Alternatively, keep both works as magnitudes and give the sign in words.
3. s6 b figure (`pane_vertical`): the static friction starts at the plate's top-left corner, about 75 px above the pad. Friction acts where the pad's rim touches the glass, so start it at the pad.
4. teacher.md: "Kuusi kysymystä … Kysymykset 1 ja 2 …" no longer counts the new prediction `ennuste-mittari`, which now comes first in Ennusta. Check that the numbering matches what students see.
5. s2 b reasonableness criterion: "alle puolet polttoainetehosta, kuten lämpövoimakoneessa kuuluu" reads as a law. Say "kuten pienessä moottorissa" (combined-cycle plants exceed $50\,\%$).

## Checked
- One script (scratchpad `rc.py`) recomputed every number with my own formulas and printed them beside `answers.py`. All agree:
  - tyre 286/185 kPa (−14 %/−20 %), distractor 199 kPa; aineisto 0,0602 mol, all mistake values
  - luukku 17,7 kN (54,0; 29,4; 1,8); pumppu 151,5; pallo 832 kg (87 942; 28 701); mäntä 750 J; 58,3 kW; 10,3 m; −25 °C → 34,1 ml
  - s1 562 kPa, 21,19/25,0/3,81 kJ, 650 kPa, 501 kPa, 0,42 m; s2 2183 mol, 34,9 kg, 485/174,6 kW, 84 %
  - s3: LSQ k 0,1351, θ₀ −279 °C. A brute-force search confirms the extreme lines through every ±0,3 ml bar: −264,5 and −294,4 °C. Also 1,65/1,68 mmol and the 11 K shift
  - s4 6,0 % < 8,3 %; s5 25,45, 26,7, 26,6, 17,2 g/mol; s6 11,2/18,7/37,4 kPa, safety factors 5,4/3,2/1,6
  - s7 37,2 %, 2700 MW, 64,8 GWh, 2,33·10¹⁴ J, 11,3 K; s8 60 %, −273,15 °C, 63,3 kPa; s9 1850 J, 0,1026 mol, 1173 K
- s9 is self-consistent for air: $\tfrac52 nR\Delta T = 1875\,\text{J}$ and $Q_p \approx 2625\,\text{J}$, against 1850 J and 2600 J given.
- s3 d: if the hose volume is fixed, the syringe reading alone stays ∝ T. The model answer is right.
- Sign convention $\Delta U = Q - W_\text{k}$ is used the same way in theory, map, derivation, inquiry and s9. Exactly one correct option in each choice task, and the distractor feedback is right. Rubric points add up. Scope stays in FY1/FY3/FY4; the force diagrams have the right forces.
- Hash f61a9711aa23165b at the start and the end.

## Scores
Physics 4/5 · Numbers 5/5 · Consistency 3/5 · Assessment 4/5
