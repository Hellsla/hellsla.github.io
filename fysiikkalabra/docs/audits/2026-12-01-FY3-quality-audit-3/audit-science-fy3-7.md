VERDICT: PASS
CONTENT-HASH: 8c7802a262788fc7

## Blocking

## Polish
- lessons/FY3/fy3-7/lesson-answers.py:1 — only computes the retrieval item; the inquiry's numeric answers (siirto 188 W, check-2 0,597 kg), its mistakes and the 1130/565/83,5/167 s model values are not computed from task data (all recomputed correct here) — add them so a later edit is checked (Minor).
- lesson.md:195 — "Vakiopaineessa lämpötila ei muutu olomuodon muutoksen aikana" drops "puhtaan aineen", which Ydinajatus, Tiivistelmä and the misconception section state — add it for consistency (Minor, B-type but stated nearby, so not blocking).
- lessons/FY3/fy3-7/sim.js:758 — code comment "the energy breaks the bonds between particles" contradicts the guardrail wording the lesson uses; not shown to students — reword to "changes the interactions between particles" (Minor).
- lessons/FY3/fy3-7/sim-spec.md — names the reset button "Nollaa"; sim.js has "Alusta" — align (Minor).

## Checked
- Every number recomputed in one script with own formulas: retrieval 21 s / 0,048 s, plateaus 1130, 565, 83,5, 167 s, r/s ≈ 6,77, r/(c·100 K) ≈ 5,4, s/c ≈ 80 K, worked example 2,34 MJ/kg (+3,7 %, 133 g), 167 kJ, 66,8 kJ, 188 W (mistakes 27,8 W, 11 300 W), 0,597 kg (mistakes 0,677, 4,04), 0,54 kg, check-3 264 J and ratio ≈ 9,6: all agree.
- Model conditions: pure substance, constant pressure stated at the claims; pV work fraction "pieni osa" correct (≈ 7,5 % of r); steam volume ≈ 1700× correct.
- Mechanism: energy raises interaction energy, mean kinetic energy unchanged, molecules intact; guardrail wording used throughout, condensation/freezing release energy.
- Heating-curve figure: ice and steam slopes 2,0× water's (c ratios 2,0 and 2,1); plateau lengths declared not to scale. Phase diagram: melting line leans left (water), mountain point lower p and T.
- Worked example: symbolic first, loss direction (r too large) correctly argued, rounding justified.
- Sim: piecewise Q = Pt model matches lesson values; piston at 101 kPa explains the 100 °C plateau and c_p of steam; open and rigid vessel limits stated; values called model values.
- Experiments: exp-1 locks m, varies P; exp-2 locks P, varies m; simState exposes tMelt and tBoil at the initial values.
- Predictions and checks: exactly one correct option each, every distractor wrong with right feedback; the one named-speaker item has Bea right once only.
- Johtopäätös model answer and exit ticket agree with theory and guardrails.
- Scope: FY3 "olomuodon muutokset", no FY4 content.

## Scores
- 1 Physics and mathematical correctness: 5 — all numbers, models, conditions and mechanisms correct; only minor consistency polish.
- 6 Experimental reasoning (physics of models and uncertainty): 5 — experiments isolate one variable, model values separated from measurement, worked example reasons the systematic loss direction.
- Findings: all four Minor; none A or B blocking.
