VERDICT: PASS
CONTENT-HASH: e1b46c2fca213721

## Blocking

## Polish
- assets/sims/fy5/fy5-11/sim.js drawField — the white Huygens wavelets in the gap view have the radius r = φλ + mλ. The field's crests come from the Kirchhoff phase e^{i(kr − π/4)}, so they sit at r = (φ + m + 1/8)λ. The circles therefore trail the bright crests by λ/8 (5 px at λ = 2,0 cm). This is barely visible. If you want them to match, use r0 = (phase + 0.125)·lam.
- lesson.md:30 — "eikä mikään vedä sitä alas" (carried from round 1): the rope's tension does pull the ring back. Better: "mikään ei pidä sitä paikallaan".
- inquiry.json ennuste-3 / johtopaatos — the feedback quotes θ = 8,7° and 17,6°, but the readout shows whole degrees (9°, 18°; shot exp-koe-3). Quote the angles as the readout shows them.
- lesson.md Diffraktio — the text says "selvästi kapeampi, b < λ", but in the model θ reaches 90° only when b ≲ 0,6λ. This is a fair simplification (C), so it is not a finding.

## Checked
- Round-1 Blocking item is fixed. The caption (lesson.md:64) now says the wave behind the gap is weaker and weakens towards the sides, and that the picture shows it equally strong for clarity. This agrees with the model: at b = λ, θ ≈ 37°.
- koe-3 intro: "kulman θ, jonka sisällä aalto on voimakas kaukana raosta" fairly describes the far-field half-amplitude angle in calc (C).
- One script recomputed every number with my own formulas and printed them next to lesson-answers.py. All agree: kertaus 20 m and its distractors 1,25 / 0,050; ennuste-1 60°; siirto 55°; tarkistus-2 1,5 and its mistakes 150 and 0,00135; exit ticket 65°; worked example 50° / 50° / 40°; continuous-slit θ 90 / 37,1 / 17,6 / 8,7°, koe-4 11,6 / 23,7 / 37,1°. The sim's discrete sum is within 0,3° of these.
- sim.js wall view (redrawn): the incident crests are perpendicular to dIn and the reflected crests to dR. Each wall point's wavelet radius ((sft − sin α·Δx) mod λ) is tangent to the reflected crests, because β = α. The α and β arcs open from the normal on the correct sides.
- sim.js rope (redrawn): the image-pulse model is unchanged. y_h = ∓3,0 cm, the fixed end stays at 0, the free ring swings to 6,0 cm, and the v arrow flips direction after the reflection.
- sim.js gap and obstacle: the field, θ and AP physics are unchanged. The ±θ dashed lines start at the gap. The barrier reflection is left out, and the model box says so.
- koe-1…4: each setup isolates the varied parameter, and the measured keys (beta, pinta, yh, suhde, theta) are in simState.
- Every choice item has exactly one correct option, and each distractor's feedback is correct.
- Huygens derivation of the law of reflection (congruent triangles) is correct, and figure 6 agrees.
- Scope: everything is inside FY5's central contents (reflection, Huygens, diffraction).
