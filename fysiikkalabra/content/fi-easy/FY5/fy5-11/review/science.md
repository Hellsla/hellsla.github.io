VERDICT: PASS
CONTENT-HASH: 2be2207ee2d8d33c

## Blocking

## Polish
- lesson.md:59 — diffraction figure, left panel (b ≈ 4λ): the curved ends of the fronts run into the shadow all the way to the barrier in nearly the same line weight as the straight parts, so the wide slit seems to fill the shadow too, although the text says the front curves only at the edges (model: θ ≈ 9°) (C) — fade the curved ends, or say in the text that the wave is weak there.
- inquiry.json:355 — water waves "from millimetres to tens of metres": long ocean swell reaches hundreds of metres (C) — "voi olla millimetreistä satoihin metreihin".
- assets/sims/fy5/fy5-11/sim.js:158,241 — the velocity arrows are labelled plain v, while the rope figure now has v with an overline — use the same notation.

## Checked
- Every number recomputed in one script with my own formulas, equal to lesson-answers.py: kertaus 20 m (mistakes 1.25, 0.050), ennuste-1 60°, wavelet radius 0.60 m, example 50°/50°/40°, siirto 55° (total turn 180°), tarkistus-2 1.5 (mistakes 150, 0.00135), exit ticket 65°.
- θ from the continuous-slit integral: 8.7/17.6/37.1/90° at b = 8/4/2/1 cm, λ = 2 cm; 11.6/23.7/37.1° in koe-4; 23.7° at b/λ = 1.5. The sim's discrete sum is within 0.3°.
- sim.js read: image pulses (fixed end 0, free end 2A), wall wavelets and reflected crests, Kirchhoff sum, Babinet obstacle; limits are stated in the model box. Not run by me this time: judged from the code, the captures and the passed sims and inquiry checks.
- Experiments isolate the varied parameter; simState holds beta, pinta, yh, suhde, theta.
- All six figures viewed: velocity arrows follow the pulses, inversion only at the fixed end, α = β = 40°, AB ⟂ BC and AD = BC, rays perpendicular to fronts.
- Computed ripple picture: slit about one wavelength wide, semicircles that fade sideways, as the caption now says.
- Fixed-end cause and the congruent-triangle derivation are correct.
- Each choice item has exactly one correct option; distractor feedback is right.
- Theory, summary, model answers and exit ticket agree; scope is inside FY5.
- The Selkeä suomi text was read in full; the hash is the same at start and end.
