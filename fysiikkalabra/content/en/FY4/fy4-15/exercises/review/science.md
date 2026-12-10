VERDICT: PASS
CONTENT-HASH: 1187d639bb600898
SCOPE: delta added-exercise from ef00abf4751d27fa base 7c23a78e2fbb
## Blocking

## Polish
- content/en/FY4/fy4-15/exercises/exercises.json (fy4-15-L2-11 text) — the fi-easy version adds "the order of magnitude is the nearest power of ten". The English text does not say what "order of magnitude" means here, and the feedback uses a factor-3 rule. Adding one sentence would make the convention explicit (optional).

## Checked
- Hash 1187d639bb600898 at the start and the end; only fy4-15-L2-11 judged (delta: added exercise).
- Model: mass flow $\rho A v$, power $\tfrac12(\rho A v)v^2 = \tfrac12\rho A v^3$, the undisturbed-wind reference power of the lesson; $A = 1\,\text{m}^2$, flow perpendicular (stated).
- My recomputation: $v = 13.89\,\text{m/s}$, $P = 1728\,\text{W}$, so $10^{3}\,\text{W}$ (mantissa 1.7 < 3). The range 45…55 km/h gives $1.26\cdot10^{3}…2.30\cdot10^{3}\,\text{W}$; the head estimate ($v = 14$) gives $1.77\cdot10^{3}$. All match the text.
- Distractors: $v^1$ gives 8.96 W ($10^{1}$), $v^2$ gives 124 N ($10^{2}$; its unit is really a force) and km/h unconverted gives $8.06\cdot10^{4}\,\text{W}$ ($10^{5}$, $3.6^3 = 46.7 \approx 47$). Each is really wrong with correct feedback; exactly one choice is correct.
- Reasons: one correct. The feedback on the other three is right in its physics and numbers.
- $\rho = 1.29\,\text{kg/m}^3$ (MAFY, 0 °C) is given in the task, consistent with L1-09. The efficiency remark 0.4…0.5 agrees with the lesson (wind below 50 %).
- answers.py asserts pass; its numbers match the translation (same numbers and powers of ten as the Finnish set).
- Solution complete: asked, principle, assumptions, conversion, formula, estimate, closer calculation, answer, reasonableness.
