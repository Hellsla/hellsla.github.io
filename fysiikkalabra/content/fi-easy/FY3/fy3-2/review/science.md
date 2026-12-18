VERDICT: PASS
CONTENT-HASH: 73c6ba289a0737e7

## Blocking

## Polish
- lessons/FY3/fy3-2/sim-spec.md:1 — "työ muuttuu lämmöksi" breaks the heat-into guardrail. Students never see this file, and the sim's `model` box says it correctly ("kasvattaa laatikon ja lattian sisäenergiaa") — change it to "muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön" so the spec and the model box agree.
- lesson.md:145 (crane caption) — "Kuorman potentiaalienergia kasvaa" uses an FY4 term (E_p is FY4 in the scope notes). The theory says "Nostetun kappaleen energia kasvaa" — use the same words here.
- lesson.md:105 — "siirtymän suuntainen osa eli komponentti" touches FY4 vector components. Every task only uses parallel or perpendicular forces, so this is a fair qualitative mention (C). Optional: drop "eli komponentti".
- inquiry.json joule feedback — Joule's 1850 value of 772 ft·lbf/BTU is about 4,15–4,16 J/(g·°C). "noin 4,16 J" is fine; no change needed unless a source link is wanted.

## Checked
- Recomputed in one script: retrieval G = 98 N; pred-1 600 → 1200 J; pred-2 120 → 30 W; pred-3 1,96 kJ distractor; siirto P = Fv = 240 W (mistakes 9,6 and 0,24 are what they say); check-1 ratio 3; check-c2 98 J (590 J and 490 J distractors as their feedback says); check-2 180 J (mistakes 240 and 120 J); exit 20 J; pysähdy 30 W. All match.
- Worked example: solved symbolically first as the triangle area ½F_max s = 4,0 J, with the right sig-fig reason and a real check by mean force. The spring figure really is to scale (40 N at y = 99, 0,20 m at x = 394,5).
- Conditions are stated where each formula is used: W = Fs for a constant force along the motion; the area under the (s,F) graph for a changing force; W = mgh for a lift at constant speed (F = G); P = Fv for steady motion with the force along it.
- Causality: Joule's experiment is told as work raising internal energy, with heat as the other way to transfer energy. The heater's electrical energy becomes internal energy and goes to the stones and air as heat. Friction work raises the surfaces' internal energy. No student-facing "lämmöksi".
- Joule table (marked simulated, invented values): ΔU/W is about 0,99 to 0,992 on every row, so the "same-direction loss to the surroundings" reading holds. The heat-as-substance distractor is wrong and its feedback explains why.
- Carrying: pred-3 and check-c2 correctly give W = 0 for the perpendicular holding force. Cem's feedback states the conditions (constant speed, air resistance neglected).
- Sim code: W = F·s and P = W/t. Speed changes only the pace (u advances by Δt·speed/t). The progress bar and the graph area grow linearly with u. The `model` box says it computes from the formulas and does not measure.
- exp-1 (F and t locked, s varied) and exp-2 (F and s locked, t varied) each isolate one variable. Their example values fall inside the slider ranges, and `simState` gives W and P.
- The conclusion's model answer calls the sim's numbers model values, not proof, and points to Joule's experiment as the measured evidence.
- Scope is FY3: W = Fs, graphical integration and Joule's experiment. No cos α, no E_k, no work-energy theorem.
- Hash taken at start and end: 73c6ba289a0737e7.
