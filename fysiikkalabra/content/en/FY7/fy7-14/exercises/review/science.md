VERDICT: PASS
CONTENT-HASH: 3f2e828fc2f8483e
SCOPE: delta added-exercise from 291696921cfea191 base 267855b7335a

## Blocking

## Polish
- content/en/FY7/fy7-14/exercises/exercises.json:290 (fy7-14-L2-09, choice $10^{-6}\,\text{m}$) — the feedback gives $5.5\cdot10^{-7}\,\text{m}$ but does not say why that is order $10^{-6}$; the correct option explains its rounding ("above 3") — add "the factor 5.5 is above 3, so $10^{-6}\,\text{m}$".
- content/en/FY7/fy7-14/exercises/solutions.md:47 (carried over, not part of this delta) — $\frac{1{,}00}{n_\text{c}}$ still has a decimal comma in the English text — $1.00$.

## Checked
- Delta: only fy7-14-L2-09 was added (order-of-magnitude choice task with a reasoning pick); the other 23 exercises were not re-reviewed.
- Physics: quarter-wave antireflection coating, both reflections invert (air < coating < glass, implied by "antireflection coating"), destructive $2nd = \tfrac12\lambda$, thinnest $d = \lambda/(4n)$, at normal incidence. This is the brief's formula and notation.
- Recomputed: $d = 550\,\text{nm}/(4\cdot1.38) = 99.6\,\text{nm} = 9.96\cdot10^{-8}\,\text{m}$, order $10^{-7}\,\text{m}$; for 500…600 nm, $9.06\cdot10^{-8}$…$1.09\cdot10^{-7}\,\text{m}$, the same order. Agrees with answers.py and its asserts.
- Distractors recomputed: nm read as metres → $99.6\,\text{m}$, order $10^{2}$; nm read as µm → $9.96\cdot10^{-5}\,\text{m}$, order $10^{-4}$; $d = \lambda$ → $5.5\cdot10^{-7}\,\text{m}$, order $10^{-6}$. Each is really wrong and each feedback names the slip. Exactly one correct option.
- Reasons: exactly one correct; $\lambda/4 = 137.5\,\text{nm}$ is also order $10^{-7}$, and the feedback rightly says the order is the same but the reasoning is wrong; the "no conversion" and "whole wavelength" feedbacks are right.
- Solution complete: given, find, principle with its reason, symbolic form first, head estimate then closer calculation, conversion $1\,\text{nm} = 10^{-9}\,\text{m}$, real reasonableness checks (wavelength range; $99.6/550 \approx 0.18$; about a thousandth of a hair's $10^{-4}\,\text{m}$).
- Hash 3f2e828fc2f8483e at the start and at the end.
