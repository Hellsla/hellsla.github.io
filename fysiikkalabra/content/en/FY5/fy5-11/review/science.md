VERDICT: PASS
CONTENT-HASH: b926307377b4e8df

## Blocking

## Polish
- lesson.md:64 — the caption says "the picture shows it with the same contrast", but the picture itself fades: measured crest contrast at 200 px from the slit is 84 on the axis, 39 at 40° and 15 at 60°. Only the overall gain is raised (ripple_model.py). The physics stated is right, but the picture is misdescribed; the alt text has the same fault — "For clarity the wave behind the slit is amplified in the picture to match the incoming wave straight ahead of the slit; it still fades towards the sides."
- lesson.md:30 — "nothing pulls it down": the ring does come back down with the rope; what is meant is that the support exerts no downward pull — "the rod does not pull it down".
- lesson.md:66 — a wavelength of about a metre fits the low tones of speech (about 300 Hz), not its kHz parts (C) — "the low tones of speech".

## Checked
- Every number recomputed in one script with my own formulas (continuous-slit integral), equal to lesson-answers.py: kertaus 20 m, ennuste-1 60°, example 50°/50°/40°, siirto 55° (total turn 180°), tarkistus-2 1.5 (mistakes 150, 0.00135), exit ticket 65°. θ = 8.7/17.6/37.1/90° at b = 8/4/2/1 cm; 11.6/23.7/37.1° in koe-4. The sim's discrete sum is within 0.3°.
- The simulation was run on this language's preview page (no errors): y_h −3.0 and +3.0 cm, β = 60° and surface angle 30° at α = 60°, θ 8.7/17.6/37.4/90.0°, amplitude at P 33 % at b = 8 cm.
- sim.js: image pulses keep the fixed end at 0 and swing the free end to 2A; the wall wavelets touch the reflected crests; Kirchhoff sum and Babinet obstacle are right; limits are stated in the model box.
- Experiments isolate the varied parameter; simState holds beta, pinta, yh, suhde, theta.
- Figures viewed: law of reflection drawn at 40°; Huygens AB ⟂ BC, AD = BC, half-radius midpoint wavelet tangent to CD; diffraction gap 4λ; rope inversion.
- The fixed-end cause and the congruent-triangle derivation are correct.
- Each choice item has exactly one correct option; distractor feedback is right.
- Model answers, summary, exit ticket and theory agree; the scope is inside FY5's contents.
- The English text was read in full; the hash is the same at start and end.
