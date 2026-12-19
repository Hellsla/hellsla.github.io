VERDICT: FAIL
CONTENT-HASH: 45ae575a22616f33

## Blocking
- lesson.md:80 (electron-microscope figcaption) — **A, causality.** "Elektroneilla on aaltoluonne, ja siksi laite näyttää paljon pienempiä yksityiskohtia kuin valo." Light has a wave nature too, so wave nature cannot be why the electron microscope resolves finer detail. The real reason is that the electrons' wavelength is much shorter than that of visible light. — Fix: give the real reason in a way that stays in scope (the de Broglie wavelength is excluded): "Laite kuvaa näytteen elektronisuihkulla, ja se erottaa paljon pienempiä yksityiskohtia kuin valomikroskooppi." Or, if the teacher accepts a qualitative mention: "...koska elektronien aallonpituus on paljon lyhyempi kuin näkyvän valon." (The standard-Finnish lesson, content/fi/FY8/fy8-4/lesson.md:78, has the same claim. It is outside this review.)

## Polish
- lesson.md:195 (Yleinen virhekäsitys): the sentence "osuus pysyisi samana kuin yhden raon kanssa" assumes that the two single-slit patterns almost coincide (slits close together compared with the width of the envelope). The sim and the figure use that model, so this is fair at this level (C). A clause such as "kun raot ovat lähekkäin" would make it exact.
- inquiry.json compton-data: Compton also measured an unshifted line at every angle (scattering from bound electrons). The table leaves it out, which is acceptable for a "model values" table, but "mittaukset noudattivat niitä" slightly overstates the match.

## Checked
- I recomputed everything in one script: worked example (hf = 3,138·10⁻¹⁹ J, 3,19·10⁵ 1/s, d = 940,8 m, 0,0013 photons in the apparatus, 1 mW laser 3·10¹⁵ 1/s, attenuation 10¹⁰). Photon momenta 1,33·10⁻²⁷ and 9,32·10⁻²⁴ kg·m/s (ratio 7032). Compton table from λ_C = 2,426 pm (0,0718/0,0735/0,0752/0,0760 nm). Every value matches lesson-answers.py.
- tarkistus-2: 794,9 eV, Δλ consistent with θ ≈ 89°, hints and mistakes (1,273·10⁻¹⁶ J; hc/Δλ = 5,17·10⁵ eV) right. Two significant figures justified by Δλ.
- siirto: F = 2IA/c = 290,5 µN. The mistakes (145,3; 9,08; 2,905·10⁻⁴) and 29,6 mg are right.
- virhe: 1,27·10⁻³⁶ against 1,27·10⁻²⁷ kg·m/s. Exactly one correct option, and the distractor feedback is right.
- Sim replay with my own Park–Miller implementation: one slit at x0 = 1 mm gives 43/1000 (expected 4,27 %), both slits 3/1000 (0,27 %). The electron and path-measured runs use the same distribution and seed, so the 43 and 3 quoted in ennuste-1, ennuste-2 and johtopaatos are right.
- koe-1/koe-2: the initial and locked values isolate raot or reitti. simState gives N, n and osuus. The adapter's x0 slider range includes 1 mm.
- sim.js implements the calc box's cos²·sinc² model. Path measured gives the envelope only, and the wave rings come from one slit only. The model box states every simplification (same scale for photons and electrons, ideal path detector, one quantum at a time, the probability wave is not measurable).
- Figures: in the patterns figure the two-slit peak is twice the one-slit peak (equal totals, correct). The option figures show the four intended patterns. The Compton diagram is marked not to scale, and its momentum triangle is right.
- Predictions, kertaus, compton-data and tarkistus-1: each has exactly one correct option, and every distractor's feedback gives the right physics. pysahdy numbers (200, 2000, √N ≈ 14 and 44) are right, and so is the exit ticket (700/450 ≈ 1,6).
- Scope: photon momentum, Compton effect, single-quantum double slit, four photon models. No de Broglie wavelength.
