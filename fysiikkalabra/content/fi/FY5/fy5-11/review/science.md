VERDICT: PASS
CONTENT-HASH: 4002b072615a7fce

## Blocking

## Polish
- assets/sims/fy5/fy5-11/sim.js:106 — the rako readout still shows θ in whole degrees (`tx(theta, 0)`: 9°, 18°), while ennuste-3 feedback and the johtopaatos model answer quote 8,7° and 17,6° (carried from round 1). Fix: show one decimal, or quote 9° and 18°.

## Checked
- inquiry.json koe-3 intro "jonka sisällä aalto on voimakas kaukana raosta": correct and more exact than before. The sim's dashed lines (sim.js:244) are drawn at `theta = thetaHalf(b, λ)`, the far-field half-amplitude angle (sim.js:11, 31). Near the slit the field does not yet have that angular shape, so the added "kaukana raosta" states the condition the angle needs.
- lesson.md:64 ripple-model caption "heikompi ja heikkenee sivuille päin": recomputed the single-slit far-field amplitude sin(π b sinθ/λ)/(π b sinθ/λ) for b = λ. It falls steadily from 1 at 0° to 0 at 90° (0,95 / 0,64 / 0,28 / 0,06 at 10/30/50/70°), and the half-amplitude angle is ≈ 37°, matching the sim's 37,4° at b = λ. The claim is right and agrees with the theory and the sim. The contrast caveat and the "no reflected wave" note remain.
- The two changed sentences contain no numbers or symbols. Nothing else in the lesson depends on them; predictions, feedback and experiment setups are unchanged from the version I passed.
- Content hash 4002b072615a7fce at the start and at the end.
