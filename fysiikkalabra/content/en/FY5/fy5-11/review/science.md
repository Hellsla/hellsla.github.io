VERDICT: PASS
CONTENT-HASH: 249f788b3cb31d27

## Blocking

## Polish
- inquiry.json:115, 120, 124, 303 — the feedback and the conclusion's model answer give $\theta = 8.7^\circ$ and $17.6^\circ$, but the sim reads θ with no decimals ($9^\circ$, $18^\circ$, $37^\circ$), so the student never sees the quoted values. Write $9^\circ$ and $18^\circ$, or show one decimal in the readout.
- lesson.md:64 — the ripple-tank caption says the wave behind a slit one wavelength wide spreads "over the whole region". In the lesson's own model, when $b = \lambda$ the half-amplitude angle is about $37^\circ$ and the far-field amplitude falls to zero at $90^\circ$. The fronts are semicircles, but the wave is weak at the sides, and the text keeps "the whole area" for $b < \lambda$. Say "semicircular fronts, strongest straight ahead" instead.
- lesson.md:66 — "Sound bends from a door into a corridor, because the wavelength of speech is of the order of a metre": the main part of speech is about $0.3$–$1\,\text{m}$, so the claim is fine at this level (C). Reflections from the walls also help; this is optional to add.
- sim-spec.md — the obstacle's amplitude at P when $b = 8.0\,\text{cm}$ is $33\,\%$ in the model (lesson-answers.py and my integral give $32.6\,\%$), but the comment in lesson-answers.py says $30\,\%$. No student-facing text uses this number.

## Checked
- I recomputed in one script every number in the lesson and the inquiry, with my own formulas, and compared them with lesson-answers.py. All agree: λ = 20 m (distractors 1.25 m and 0.050); 60°/60°; y_r = ∓3.0 cm, free end 2A; θ(b = 8, 4, 2, 1; λ = 2) = 8.7°, 17.6°, 37.4°, 90° (continuous-slit sinc gives 8.7°, 17.6°, 37.2°, 90°); koe-4 gives 11.7°, 23.8°, 37.4°; b/λ = 1.5 (mistakes 150 and 0.00135); θ = 23.8°; siirto 55° with a total turn of 180°; worked example 50°, 50°, 40°; exit ticket 65°; wavelet 0.60 m.
- The Huygens proof of β = α is correct: right angles at B (ray ⟂ front) and D (radius ⟂ tangent), and congruent triangles. Figure 6 matches it.
- Fixed-end and free-end reflection: the mechanism (the wall's reaction, a frictionless ring) and the image-pulse model in sim.js are right. The energy argument in the ennuste-2 distractor's feedback is right.
- Diffraction: the condition (b ≲ λ strong, b ≫ λ edge bending only) is stated the same way in the theory, the summary, the glossary, the feedback, the tarkistus-3 model answer and the sim.
- sim.js: 2D Kirchhoff sum with sources ≤ λ/8 apart, Babinet for the obstacle, θ as the far-field half-amplitude angle. It matches the calc box. The model limits are stated: no reflected wave at the slit, constant depth, slowed animation.
- Experiments 1–4 lock the right variables. simState carries beta, pinta, yh, suhde and theta at the initial values.
- Every prediction, the find-the-error task and the checks have exactly one correct option, and the feedback on each distractor is physically right.
- Scope matches the FY5 central contents (reflection, Huygens, diffraction). The formula section is named after its law.
