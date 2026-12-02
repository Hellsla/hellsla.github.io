VERDICT: PASS
CONTENT-HASH: a982cf33325d2acc

Quality audit (science, full), 2026-11-30. Counts: Critical 0, Major 0, Minor 3.

## Blocking
(none)

## Polish
- **Minor (C/B, definitions)** lesson.md Ydinajatus: "Kaksi samankokoista kappaletta voivat olla **eripainoisia** … mäntykuutio on kevyt … rautakuutio raskain". The glossary says mass is not weight, yet the paragraph that defines mass reasons about weight. Fix: "voivat olla massaltaan erisuuria" (the Miksi question's "tuntua eripainoisilta" is a sensation and can stay).
- **Minor (assessment/rounding)** inquiry.json `siirto` solution and the lesson's "Mittalasin lukemassa on epävarmuutta" agree. The exercise L2-03, though, says "tilavuus $10\,\text{ml}$ luetaan asteikolta noin $1\,\text{ml}$:n tarkkuudella". That contradicts the lesson's own point that a difference carries both readings' uncertainty (about ±2 ml on 10 ml). Fix: give the reason as "lukemien erotus on noin $(10 \pm 2)\,\text{ml}$, joten tuloksessa on korkeintaan kaksi merkitsevää numeroa".
- **Minor (completeness)** lesson-answers.py computes only `kertaus-V`. The lesson's other numbers are not recomputed there: the worked example's 15,11 kg, the `alumiini` ratios and mean 2,70, the `neste` increments and slope 0,79 g/cm³, `ennuste-1`'s 162/94/108 g, `tarkistus-1`'s 5,0/5,4·10⁻⁴ m³ and the exit ticket's 2,7 and 1,5 kg. All of them are right (my script), but none is under test. Fix: add them to lesson-answers.py.

## Checked
- Recomputed in one script, every value agreeing: the worked example $\rho a^2L = 15{,}11\,\text{kg} \to 15\,\text{kg}$ (2 s.f., limited by 4,0 cm); kertaus $6{,}4\cdot10^{-5}\,\text{m}^3$ and its three distractors (64, 6,4·10⁻³, 0,64); metalli $\Delta m/\Delta V = 8{,}96$, least-squares 8,962, mistakes 0,112 and 7,17; siirto 2671 → 2,7·10³ with mistakes 2,67, 984 and 2,67·10⁶; tarkistus-2 4,00 kg with mistakes 4·10⁶ and 100.
- The `alumiini` ratios 2,68–2,72 deviate at most 0,83 % from the mean 2,698, with alternating signs, so the feedback "alle prosentin, ei systemaattista suuntaa" is true. The `neste` fit gives slope 0,7885 and intercept 42,10 g; its ratios 2,9/1,8/1,5/1,3 and increments are right.
- Every choice item has exactly one correct option. Every distractor is really wrong and its feedback names the reason.
- The cubes figure: bars 9,5 : 51,5 : 150 px = 5 : 27 : 79 g, to scale as claimed. The m(V) graph's lines, points and slope triangle (ΔV 20 cm³, Δm 157 g) are to scale.
- The displacement photo reads 40 ml and 70 ml on its 10 ml ticks, matching the labels.
- The density table is consistent with MAFY within P9 tolerance. Its conditions are stated (room temperature, ice at 0 °C, pine typical).
- Conditions stated where the model is used: pure substance at a given state, T and p; full immersion for displacement; container mass as the intercept $m_\text{yht} = \rho V + m_0$; a physical reason for the line through the origin.
- Guardrails: the slope is read from the fitted line, far-apart points; the data are labelled as example values; "mittausepävarmuuden rajoissa" used, no "koskaan".
- Floating (iceberg, oil) is explained by density comparison only: a fair simplification (C) inside FY1 scope.
- tarkistus-3: the nickel value 8,91 g/cm³ and its magnetism are correct, and the criteria ask only what the task gives.

## Scores
- Dimension 1 (physics and maths correctness): **4**. Every number, figure and option is right and the conditions are stated; only minor imprecision (mass/weight wording, an untested lesson-number script).
- Dimension 6 (experimental reasoning, science side): **4**. Labelled example data are interpreted (constant ratio, two-point vs fitted slope, container intercept) and uncertainty is discussed qualitatively. No numeric uncertainty is propagated in the inquiry itself.
