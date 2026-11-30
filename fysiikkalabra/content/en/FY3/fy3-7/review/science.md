VERDICT: PASS
CONTENT-HASH: 344e66f351c4c873

## Blocking

## Polish
- lessons/FY3/fy3-7/lesson-answers.py:9 — computes only the recap item; the inquiry's other numbers (1130/565 s, 83.5/167 s, 188 W, 0.597 kg, the mistakes 27.8, 11300, 0.677, 4.04, the check-3 264 J) and the worked example's 2.34 MJ/kg are not computed there (all recomputed by me and correct) — add them so the file covers what its docstring promises.
- lessons/FY3/fy3-7/sim.js:747 — code comment "the energy breaks the bonds between particles" goes against the guardrail wording the lesson uses everywhere else — change it to "changes the interactions and raises the interaction energy between particles" (no student sees it).
- lesson.md:181 — "At constant pressure the temperature does not change during a change of state" leaves out "for a pure substance", which the Key idea text and the summary say — add the words, so the formula section matches them.
- inquiry.json siirto prompt — "evaporates from its tank" describes a boiling humidifier — "vaporises (boils off)" would match the model $Q = rm$ at 100 °C.
- lesson.md:121 — "Steam takes up about 1700 times as much space as water": at 100 °C the ratio to the liquid is about 1600 (958/0.598), and 1700 holds only against water at about 4 °C. It is fine as an estimate (C). Optional: "about 1600–1700 times".

## Checked
- Every inquiry and lesson number recomputed in one script with my own formulas (recap 20.95 s; pred-1/2 durations, ratio r/s = 6.77; worked example 2.34 MJ/kg, +3.7 %, 133 g; r/(100c) = 5.39; s/c = 79.7 K; 66.8 kJ; 188.3 W; 0.597 kg; check-3 2524 J vs 264 J, ratio 9.6). All agree.
- Worked example: symbolic first, Q_h = Q_v basic equation, 3 s.f. justified (5 min exact), the sign of the loss error is right (losses give too large an r).
- Ratings of each option (exactly one correct per choice item), and every distractor's feedback in pred-1–3, virhe, check-1, check-c2: physics right.
- Guardrails: interaction-energy wording, molecules stay intact, part of r is pΔV work (≈7.5 %, "small part" right), constant T only for a pure substance at constant p, condensation releases energy.
- Sim: piecewise Q(T) model matches the theory; the piston and constant-pressure assumptions, and the open-pan and rigid-vessel limits, are stated in the Model box; durations are called model values.
- Playwright on preview/en/fy3-7.html: simState gives tMelt/tBoil = 167/1130 s (0.50 kg, 1000 W), 83.5/565 s (2000 W and 0.25 kg), with the phases and contents right at chosen Q; the experiments isolate P or m.
- Heating-curve figure: ice and steam slopes 1.97 and 1.96 against water's 0.98 (c ratio 2.0 and 2.1). The text says the plateaus are not to scale.
- Phase diagram: the melting curve of water slopes to the left; the mountain point is on the boiling curve below air pressure; the triple point and regions are right.
- Scope: within FY3 (changes of state, latent heats, pressure dependence qualitatively).
- Exit ticket and conclusion model answer agree with theory.
