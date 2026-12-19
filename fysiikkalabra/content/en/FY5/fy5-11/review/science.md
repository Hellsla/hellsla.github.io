VERDICT: PASS
CONTENT-HASH: 5eaaa7b1d9de5db9

## Blocking

## Polish
- lesson.md:66 — "the wavelength of speech is of the order of a metre": this holds for the fundamental (about 100–300 Hz). The kHz components of speech are about $0.1\,\text{m}$. — Suggest "for the low tones of speech".
- lessons/FY5/fy5-11/lesson-answers.py:787 — the comment says the obstacle gives "30 %" at b = 8 cm, but the code computes 32.6 % (my Babinet value is 32 %). No student text quotes the number. — Correct the comment.
- sim.js:901 — the note "Blue: incoming wave, green: reflected wave" also shows in the slit and obstacle situations, where no green is drawn. — Suggest showing it in the wall situation only.

## Checked
- Round-1 Blocking (B) is resolved: the koe-3 intro (inquiry.json:212) now says "within which the wave is strong far from the slit". This states the far-field condition at the point of use, and it matches the `calc` definition of θ. The near-field band in `fy5-11-exp-koe-3-390-1.png` no longer contradicts the text.
- lesson.md:64, the new caption: "in reality the wave behind the slit is weaker and fades towards the sides" is correct. In the model the half-amplitude angle at b = λ is 37°, and the amplitude falls towards 90°. This settles my round-1 Polish item.
- I recomputed every number in one script, using my own continuous-slit integral. θ = 8.7°/17.6°/37.2°/90° for b = 8/4/2/1 cm at λ = 2 cm. The sim's λ/8 sources give 37.4°, which is fine. koe-4 gives 11.7°/23.8°/37.2°, and tarkistus-2 gives θ = 23.8° with b/λ = 1.5. Rope ∓3.0 cm (free-end peak 6.0 cm), kertaus 20 m, siirto 55°, worked example 50°/50°/40°, exit ticket 65°, and every distractor value: all match lesson-answers.py and the text.
- sim.js physics: image pulses (fixed end y = 0, free end slope 0), the normalised 2D Kirchhoff sum, the Babinet obstacle, and β from the wall wavelets. thetaHalf is the same as lesson-answers.py. The new graphics code changes no physics value.
- The experiments isolate their varied parameter. At the initial values `simState` gives beta, pinta, yh, suhde and theta.
- Predictions, virhe and tarkistus-1: exactly one correct option each, every distractor wrong, and the feedback numbers are the model's.
- The figures (wavefronts, rope inversion, diffraction, law of reflection, Huygens congruence) are correct.
- The model answers, summary and theory agree. The sim's limits are stated in `model`. The content is within the FY5 central contents.
