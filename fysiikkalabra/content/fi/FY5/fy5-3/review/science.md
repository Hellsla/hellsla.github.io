VERDICT: PASS
CONTENT-HASH: a4582a0dbd5f5f81

## Blocking

## Polish
- lesson.md:173 — the `kaavat` line names the formula *kierrostaajuus*, but the text, the glossary and the sim all call f *pyörimistaajuus*. A student sees two names for the same quantity. — If MAFY's name is kierrostaajuus, add "(kierrostaajuus)" once at line 171. If it is not, use the glossary term.
- inquiry.json koe-2 `measure` — s and t depend on when the student clicks Kirjaa, not on r, so the table mixes r-dependent v with timing noise. — Measure v only, or v and f.
- lesson.md:252 — "≈ 104 km/h" comes from 29 · 3,6 = 104,4. The unrounded value 28,9 · 3,6 = 104,0 gives the same rounded figure, so this is cosmetic.

## Checked
- One script recomputed the example (π d f = 28,90 → 29 m/s, T = 0,050 s), siirto (29,886 km/s and the mistakes 4,76, 107 589 and 29 886), tarkistus-2 (71,99 → 72,0 m/s, and the mistakes 144 and 4320), Etsi virhe (13,2 against 6,6 m/s), kertaus (9,42, 4,71, 3,0 m), the exit ticket (0,25 1/s, 4,0 s, 3,0) and ennuste-2 (1,57 and 3,14 m/s). Every value agrees with lesson-answers.py.
- sim.js uses the lesson's model: counterclockwise motion, v̄ = (−v sin θ, v cos θ), so the velocity is tangent with magnitude 2πr/T. After the release the puck moves on a straight line with the release velocity. The time to the boards, √(R² − r²)/v, puts the puck exactly at R = 3,8 m (I checked this numerically).
- The sim measures α and v_irti from the puck's displacement, not by setting them, so they come out as 90° and v. Δv̄ over T/12 is 2v sin 15° = 1,63 m/s at r = 2 m, T = 4 s, which matches the capture. Δv̄ becomes 0 from the moment of release, because `before` is clamped to rel.t. The model and calc boxes describe this correctly. The fixed arrow scale in the panel is stated in the model box.
- Experiments: initial values lie on the slider grid. Koe-1 and koe-2 lock T and vary r; koe-3 locks r and varies T. simState gives alpha, v, vIrti, s, t and f.
- Ennuste-1: of the four option figures, only the tangent one is right. The radial, curving and in-between paths are each drawn correctly as wrong, and each feedback gives the actual reason (no outward force, no memory of the path).
- Exactly one option is correct in every choice item, and every distractor's feedback is correct.
- Causality: N1 explains the straight path after the release, and N2 explains why a changing direction needs a net force pointing inward. Friction is neglected and stated as such at each point of use.
- Scope: no angular quantities and no a_n here; the acceleration's magnitude is deferred to the named next chapter.
- The figures are right: the tangent figure, the Δv̄ triangle (Δv̄ points inward), the two-radii figure (said to be to scale: arc and arrow ×2) and the release figure.
- The moukari model answer is a level-appropriate simplification (C), and air resistance is stated as small.
