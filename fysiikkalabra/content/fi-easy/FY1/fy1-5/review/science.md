VERDICT: PASS
CONTENT-HASH: f0005311183d9597

## Blocking

## Polish
- lesson.md:211, inquiry.json hook — the course brief gives the heliopause crossing as 119,7 AU (NASA/JPL); the lesson uses 119,0 AU from Burlaga et al. 2019. That source is published and the lesson cites it, so it is not an error. If fy1-2 or the exercises use 119,7 AU, add one sentence on the difference (the guardrail "numbers agree between chapters").
- lesson.md:211 — "nopeus … oli silloin 15,341 km/s": 15,341 km/s is JPL's present (2026) value. In 2018 the probe was about 0,1 km/s faster (the lesson works this out itself at :227). Saying "noin" or "nykyinen nopeus" would be more exact. This changes nothing material (under 1 %).
- inquiry.json aineisto feedback — the list "0,63, 0,63" shows 0,625 rounded up, while lesson-answers.py's comment says 0,62. This is cosmetic.

## Checked
- I recomputed every number of the lesson and the inquiry in one script with my own formulas. All agree: worked example (2922 d, 0,0088602 AU/vrk, 144,89 → 144,9 AU, 2,17·10¹⁰ km, check 3,2 AU/a), the Feb 2026 model value 142,6 AU, the gravitational slowing of about 0,10 km/s over 8 a, the three pysähdy items, the transfer task 390 m (its mistakes 1092 and 270 are right), the second graph task 4,0 m, Etsi virhe 23 m against 33 m, koe-2 ratios 5,0 and 3,5, aineisto ratios and fit (v ≈ 0,49 m/s, s₀ ≈ 0,44 m), exit ticket 30 km and 10 m.
- The model s = s0 + vt states its conditions (straight line, constant v, positive direction) wherever it is used. The sign of v and |v| as speed are right. Distance is proportional to time; position is proportional only when s0 = 0. Theory, summary, checks and feedback all say the same.
- The Voyager comparison treats JPL's value correctly as distance from Earth. It gives the ±1 AU annual variation and does not claim the comparison tests the model more finely than that.
- The graph figure is to scale: both lines have v = 3 m/s, s0 = 5 m, and the slope triangle has Δt = 2 s, Δs = 6 m. The motion figure has equal spacing. The offset option figure (s0 = 4 m, 2 m/s) matches its text.
- Every choice item has exactly one correct option, and each distractor's feedback says correctly why it is wrong. The ennuste-1 prompt says the points are model values, so the scatter option is wrong.
- koe-1 and koe-2 lock s0 and v and vary only t. The simulation's simState reports s and ds at those values (checked in the koe-2 capture).
- sim.js implements s = s0 + vt. The slope readout is (pos(6) − pos(2))/4 s = v. The ranges stay inside the 60 m track. The velocity arrow is proportional to v. The model box states its limits.
- Scope: FY1 linear model only. Vectors appear only as the sign of v.
