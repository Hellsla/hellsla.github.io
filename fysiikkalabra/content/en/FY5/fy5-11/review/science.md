VERDICT: FAIL
CONTENT-HASH: 8f14ff1a4ce02b27

## Blocking
- inquiry.json:212 (koe-3 intro) — **B**: "The dashed lines show the angle $\theta$ within which the wave is strong" holds only far from the slit (the far field; θ is the half-amplitude angle there, as the `calc` box says). At the initial state $b = 8.0\,\text{cm}$, $\lambda = 2.0\,\text{cm}$, the far field begins only at about $b^2/\lambda \approx 32\,\text{cm}$, beyond the $30\,\text{cm}$ tank. So the whole visible picture is near field: the capture `fy5-11-exp-koe-3-390-1.png` shows an $8\,\text{cm}$ wide strong band lying well outside the $\pm 9^\circ$ dashed lines. The student is told the wave is strong only between the lines and sees the opposite. — Fix: add the condition at the point of use, e.g. "the dashed lines show the directions within which the wave is strong far from the slit". The sim's `lukemat_rako` label or note could say "far from the slit" too.

## Polish
- lesson.md:64 (ripple-model caption) — at $b = \lambda$ the model's own half-amplitude angle is $37^\circ$, and the amplitude goes to zero towards $90^\circ$. "Spreads in semicircles over the whole region" is true of the fronts' shape, but with the equal-contrast picture it reads as equal strength everywhere. Suggest "the fronts are semicircles, weakest sideways".
- lesson.md:66 — "the wavelength of speech is of the order of a metre": true for the fundamental (about 100–300 Hz). The higher components of speech (kHz) are about $0.1\,\text{m}$. "Of the order of a metre for the low tones of speech" would be exact.

## Checked
- Recomputed every number in one script with my own model. Continuous single-slit half-amplitude angle: θ = 8.7°/17.6°/37.1°/90° for b = 8/4/2/1 cm at λ = 2 cm (the sim's λ/8 discretisation gives 37.4°, which is fine). Also 23.7° for b/λ = 1.5, 11.6°/23.7°/37.1° for koe-4, and Babinet obstacle 84 %/71 %/32 %. The rope gives ∓3.0 cm and a free-end peak of 6.0 cm. Kertaus 20 m (distractors 1.25 and 0.050), siirto 55° (distractors 35 and 145), tarkistus-2 1.5 (distractors 150 and 0.00135), worked example 50°/50°/40°, exit ticket 65°. All match lesson-answers.py and the text.
- sim.js: the image-pulse model is right (fixed end y = 0, free end slope 0). The 2D Kirchhoff kernel is normalised: a wide slit gives a unit plane wave. The time dependence makes crests travel outwards. At the wall the incident and reflected crests meet on the wall, and the wavelet radii are right.
- The experiments isolate their varied parameter. `simState` gives beta, pinta, yh, suhde and theta at the initial values, and every slider value an experiment asks for exists.
- Huygens derivation (RHS congruence of ABC and CDA) and figure: the fronts are at 40° at both A and C, BC ⟂ AB, AD = BC.
- Law-of-reflection figure (normal, 90° − α marked), rope figure (inversion), diffraction figure (b ≈ 4λ against b < λ): all correct.
- Predictions, virhe and tarkistus-1: exactly one correct option each, every distractor wrong, and the feedback physics is right.
- The model answers (johtopaatos, tarkistus-3) and the summary agree with the theory. The sim's limits are stated in `model`.
- Scope: reflection, Huygens and diffraction are in the FY5 central contents. No interference is taught beyond the half-amplitude definition.
