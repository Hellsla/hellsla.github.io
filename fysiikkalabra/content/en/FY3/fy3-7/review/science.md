VERDICT: PASS
CONTENT-HASH: ba0c9ef6849578b3

## Blocking

## Polish
- lesson-answers.py — computes only the recap; the numbers of `siirto` (188 W), `check-2` (0.597 kg, mistakes 0.677 and 4.04) and the worked example (2.34 MJ/kg, 133 g) are not in it — add them (all recomputed correct here).
- inquiry.json `check-2` solution, Answer line — "the power 1500 W given to three figures": a rated value's trailing zeros are significant (guardrails P7), so 1500 W has four; the limiting datum is 15.0 min — say only that.
- inquiry.json `check-2` solution, Reasonableness — 180 kJ warms the 0.597 kg that boiled away by about 72 K (from about 28 °C, not 20 °C); "from about 30 °C" would make the check exact instead of "same order of magnitude".
- sim.js:790 (comment) — "the energy breaks the bonds between particles" — align with the guardrail wording (changes the interactions and increases the interaction energy); not student-facing.
- lesson.md:186 — 10 °C saturated vapour pressure 1.227 kPa; the usual table value is 1.228 kPa — check against MAFY.

## Checked
- sim.js: piecewise T(Q) with c_ice 2100, s 334 kJ/kg, c_water 4190, r 2260 kJ/kg, c_steam 2000 (c_p, piston at 101 kPa stated); Q = Pt with sliders locked while heating; tMelt = sm/P, tBoil = rm/P; simState gives tMelt/tBoil; ice/water/steam fractions follow Q; model box states the piston, open-pan and rigid-vessel limits and "model values".
- exp-1 (m locked 0.5 kg, vary P) and exp-2 (P locked 1000 W, vary m) isolate the varied parameter; recomputed 167/1130 s, 83.5/565 s; r/s = 6.77.
- pred-1, pred-2, pred-3, virhe, check-1, check-c2: exactly one correct option each; every distractor wrong and its feedback right; option figures (opt-above/half/same/double, opt-faster/apart/split/bigger) match their options.
- Recap 20.95 s (mistake 0.048 s), siirto 188.3 W (27.8, 11 300), check-2 0.597 kg, virhe 66.8 kJ, check-3 2260 + 264 J ≈ 2.5 kJ, ratio ≈ 9.6.
- Worked example: r = Pt/Δm symbolic first, 2 343 750 J/kg → 2.34 MJ/kg, +3.7 %; heat losses correctly make r too large.
- Lesson numbers: r/s ≈ 6.8, r/(c·100 K) = 5.4, s/c = 79.7 K ("0 to 80 °C"), pΔV ≈ 7.5 % of r ("small part"), volume ratio ≈ 1700.
- Heating-curve figure: ice and steam slopes 1.97 and 1.96 vs water 0.98 (ratio 2, as stated); plateau lengths marked not to scale.
- Phase diagram: water's solid–liquid line leans left; air-pressure and mountain points lie on the vaporisation curve; schematic.
- Conditions stated: pure substance at constant pressure for constant T; boiling when saturated vapour pressure equals external pressure; dew point and relative humidity at constant vapour content; chemical bonds inside molecules intact; freezing and condensation release energy.
- Saturated vapour treated qualitatively with table values, inside the B 321 scope addition; nothing beyond FY3.
