VERDICT: PASS
CONTENT-HASH: 24b0740e94848305
SCOPE: delta added-exercise from 775b15e10f821e0e base 59cea5741c08
## Blocking

## Polish

## Checked
- Hash 24b0740e94848305 at the start and the end; only fy4-15-L2-11 judged (delta: added exercise).
- Model: mass flow $\rho A v$, power $\tfrac12(\rho A v)v^2 = \tfrac12\rho A v^3$, which is the brief's $P_\text{tuuli}$ (the undisturbed-wind reference power). $A = 1\,\text{m}^2$ with the flow perpendicular is stated in Oletukset.
- My recomputation: $v = 13.89\,\text{m/s}$, $P = 1728\,\text{W}$, so $10^{3}\,\text{W}$ (mantissa 1.7 < 3). The range 45…55 km/h gives $1.26\cdot10^{3}…2.30\cdot10^{3}\,\text{W}$; the head estimate gives $1.77\cdot10^{3}$. All match the text.
- Distractors: $v^1$ gives 8.96 W ($10^{1}$), $v^2$ gives 124 N ($10^{2}$; correctly called a force) and km/h unconverted gives $8.06\cdot10^{4}\,\text{W}$ ($10^{5}$, $3.6^3 \approx 47$). Each is really wrong with correct feedback; exactly one choice is correct.
- Reasons: one correct. The feedback on the other three is right in its physics and numbers.
- The task text defines the order of magnitude as the nearest power of ten; the feedback's factor-3 rule agrees with that (6.2 and 1.7 are far from the boundary, and answers.py asserts this).
- $\rho = 1{,}29\,\text{kg/m}^3$ (MAFY) is given in the task even though the brief uses about 1,25. This is consistent with L1-09 and does not change the decade. The efficiency 0,4…0,5 agrees with the brief's Tiivistelmä (alle 50 %).
- answers.py asserts pass; its numbers match the translation (same numbers and powers of ten as the Finnish set).
- Solution complete: Kysytty, Periaate, Oletukset, Muunnokset, Kaava, estimate, closer calculation, Vastaus, Järkevyys.
