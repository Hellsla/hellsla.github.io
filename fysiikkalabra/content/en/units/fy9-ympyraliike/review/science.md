VERDICT: PASS
CONTENT-HASH: 8349226c181ca0e6

## Blocking

None.

## Polish

1. inquiry `aineisto-geo`, solution "Answer": "$T \approx 24\,\text{h}$, three significant figures, because the speed read from the graph is $3.07\,\text{km/s}$". 24 h has two figures, and $3.07$ needs a reading to about 0.8 px on the fy5-6/vr axis (0–9 km/s over 240 px). Write "$T \approx 24\,\text{h}$, two significant figures like the values read from the graph", as the GPS solution does.
2. Same solution, "Reading the graph": "the Core idea obtains from the condition $T = 1\,\text{day}$". The Key idea uses $T = 23\,\text{h}\;56\,\text{min}$. Say "one rotation of the Earth, $23\,\text{h}\;56\,\text{min}$".
3. inquiry `aineisto`, feedback on the air-resistance option: "so little air that it does not affect the uniform circular motion". Drag is small but not zero (the ISS is re-boosted). Write "hardly affects the motion during one revolution".

## Checked

- Diff since 32211944e22a42fd. I recomputed every value myself in one script:
  - GPS: $2\pi\cdot26.5\cdot10^6/3900 = 42\,693\,\text{s} = 11.86\,\text{h}$. The mistakes 42 693, 42.69 and 1.89 are right. A reading of 26.6/3.87 gives 12.0 h, which the 7 % relative tolerance accepts. The figure's real point is 26.56 Mm, 3.874 km/s.
  - Geostationary: 23.99 h. The mistakes 86 368, 86.37 and 3.82 are right. From $T = 86\,160\,\text{s}$ I get $r = 42\,157\,\text{km}$ and $v = 3.074\,\text{km/s}$.
  - Phone: 27.62 km/h. The rounded-down 27 lies inside the 3 % tolerance, and $v^2/(gr) = 0.411$ at 28 km/h.
- The new choice question has exactly one correct option, and each distractor's feedback is right.
- unit.md: $a_\text{n} = v^2/r$ at every instant; the net force points to the centre only at the top and bottom points, stated for the vertical circle without friction. $g$ in m/s².
- teacher.md: the plan adds up to 75 min. The question-5 link to s2 b (inverse square) holds. $\sqrt{gr} = 9.9\,\text{m/s}$.
- Full pass on the other inquiry answers: pedal 72.41, shovel 142.8, satellite 98.43 min, barrow 235.4, lid 9.64 Nm, ISS weight 89 %, lt-2 75 %, lt-5 200 N. Correct options, distractors and the explain model answer.
- All 26 tasks.json answers (s1–s9) match my own formulas within tolerance (s3: $k = 1.95$; least-squares fit through the origin 1.97, model 1.97).
- Rubric details checked: 92 %, 78 %, 43×, 26 %, ±1.5 g, 6.3×, 0.28×, 89 %, 2.5°, −29 %. Limit roundings (s3 d up, s8 c and s9 c down) and the point total 142 are right.
- Free-body descriptions (s1, s6, s8, s9) have no centrifugal force and the hinge force points away from the wall. Energy wording follows the guardrail (internal energy).
- Hash identical at start and end.

## Scores

Definitions 5 · Models and conditions 5 · Causality 5 · Quantitative 5 · Simplifications 5 · Consistency 4 · Assessment 5
