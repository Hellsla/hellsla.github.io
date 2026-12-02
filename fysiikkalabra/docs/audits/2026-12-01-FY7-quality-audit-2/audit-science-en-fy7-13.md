VERDICT: PASS
CONTENT-HASH: 6d253dcac3d8c893

## Blocking

## Polish
- lesson.md:227 (figure `geometry`, aria-label): it says the perpendicular segment "separates off the extra distance of the lower ray". The image marks $\Delta s$ on the upper slit's ray, and the upper ray is the longer one for the downward direction shown. Fix: change it to "of the upper ray". Minor.
- lesson.md:116 (photo caption `laser-interference`): concentric rings with a bright centre usually come from diffraction at a small round aperture or dust. "The pattern forms because laser light is coherent" is a vague causal claim. Fix: "Bright and dark rings form where the waves reinforce or cancel each other; laser light is coherent." Minor.
- lesson.md:122 against the glossary entry *diffraktio*: the text says diffraction is strong when the slit is "of the order of the wavelength", but the glossary says "of the order of the wavelength or smaller". Fix: add "or smaller" to keep them the same. Minor.

## Checked
- Every number in the lesson, inquiry.json and the exit ticket recomputed in one script with my own formulas (sin from $d\sin\theta=k\lambda$, tan from $x:L$). All agree: 14.5°, $d:\lambda=2.56$ → 5 maxima, 18.61°/33.7 cm, 6.89°/12.12°, worked example 11.20° → 647 nm (tan gives 660 nm), koe-1 11.24°/19.9, 22.95°/42.4, 40.54°/85.5 cm, koe-2 15.66/18.61/22.95°, mistakes 705.9 and 17.70°, mittaus 532.7 nm with range 529.7–535.7 (k=1: 526–536), its mistakes 1065/932/562, virhe 22.95°, siirto 61.45° (CD 23.97°, tan 41.30°, k=2 gives 1.76 > 1), tarkistus-2 36.09° (17.13°, 0.589), exit 4.0 µm.
- lesson-answers.py computes the same physics.
- Grating equation: the condition (perpendicular incidence, $\theta$ measured from the central maximum), the limit $k\lambda<d$ and the reflection-grating geometry (angle measured to the incident beam) are stated wherever they are used.
- Causality: incoherent lamps (random phase), the narrow principal maxima (phase mismatch among many slits), red deviated most in a grating against a prism's dispersion. All correct.
- Figure `pattern` (to scale): the double slit follows cos², and the 8-slit curve has 7 zeros between principal maxima with secondary peaks at ≈0.05. Correct.
- Figure `setup`: $x:L=0.337$ measured in the image. Figure `white`: the ratio of the first-order edges, the start of the second order and third-order violet at ≈1.80 times the first-order red all fit the stated numbers, and the overlap is shown.
- Predictions, check-1, recap, virhe: exactly one correct option each, and every distractor's feedback is physically right.
- Experiments: koe-1, koe-2 and koe-3 each lock the right parameters, the required values lie on the slider steps, the maxima land on the 1.80 m screen, and simState gives theta1, x1 and x2.
- sim.js implements $d=1\,\text{mm}:N$, $k\lambda<d$ (strict), $x=L\tan\theta$ and onScreen. The Mallin oletukset box states the illustrative dimming and the missing slit width.
- Scope: the double slit is qualitative and the grating quantitative, within FY7's "valon interferenssi ja diffraktio" and the grating experiment.

## Scores
- 1 Physics and mathematical correctness: 5. No physics or numeric error found; the findings are Minor wording points only.
- 6 Experimental reasoning (models and uncertainty): 5. The extreme-value uncertainty is computed correctly, the farther-maximum argument is shown with numbers, and model values are called model values.
- All three findings: Minor, C or Polish (no A/B).
