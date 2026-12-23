VERDICT: FAIL
CONTENT-HASH: 0fe9f4fe92764b05

## Blocking
- content/fi-easy/FY5/fy5-5/inquiry.json:247 — A (activity `kuukoe`, solution, "Vastaus"): the rounding reason is false: "Annetaan kolme merkitsevää numeroa, koska etäisyys ja kiertoaika on annettu kolmella numerolla." The task gives 27,32 vrk (four) and 384 400 km (at least four); the solution itself carries 3,844 · 10⁸ m and 2,724. — Give the true reason, e.g. "Vastaus pyöristetään kolmeen merkitsevään numeroon, koska sitä verrataan arvoon, joka lasketaan kolminumeroisesta luvusta $g = 9{,}80\,\text{m/s}^2$." The number 2,72 stays. The Finnish source (content/fi, same solution: "kolme merkitsevää numeroa kuten etäisyydessä ja kiertoajassa") and the English (content/en) have the same error; correct them too.

## Polish
- assets/sims/fy5/fy5-5/sim.js:115 — at r = 2,0 m a force arrow (107 px at 8 t and 8 t) is longer than the centre distance (80 px), so its head lies past the other boulder's centre. — Limit the longest force arrow also by the distance, same scale for both.
- assets/sims/fy5/fy5-5/sim.js:73 — setting the masses before r (as an initial state does) leaves an unvisited point at the old r in the graph; its value is right. — Clear the points after the initial state is set.
- assets/sims/fy5/fy5-5/sim.js:6, :93 and :113 — comments still say the forces are above the bodies. — Update.
- content/fi-easy/FY5/fy5-5/inquiry.json:350 — `siirto`: three figures are given without a reason although R has four. — Say that Earth is not an exact sphere, or answer 2642 km.

## Checked
- All numbers of the text, table, example, predictions, experiments, checks and exit ticket recomputed with my own formulas: agree.
- Simulation run at seven settings: F₁ = F₂, a₁, a₂ and F·r² match my values.
- The howto now matches the drawing: each force starts in the body it acts on; accelerations below.
- Koe 1 isolates m₂, Koe 2 isolates r; both record keys simState has.
- "Enintään 0,3 mm minuutissa": 0,300 mm at 10 t, 2,0 m.
- One correct option in each choice task; the distractors' feedback is right.
- Figures: F₁ and F₂ equal, opposite and on the right bodies; g arrows equal at r = 2R; graph points on the curve.
- planeetat arrows: about 18 px per m/s² for Mars, Earth and Jupiter; the short Moon arrow is mostly head.
- Conditions stated: point or spherically symmetric bodies, centre distance, no air resistance, rotation.
- Structure formation and charge neutrality: fair simplification (C).
