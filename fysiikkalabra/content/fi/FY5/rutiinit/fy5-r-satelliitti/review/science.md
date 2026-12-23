VERDICT: FAIL
CONTENT-HASH: 832a2eca38c25fb4

## Blocking
- **B, missing datum (`nopeus` and `kiertoaika`, fi, en, fi-easy).** Step 1 lists $\gamma M=398{,}6\cdot10^{12}\,\text{N}\cdot\text{m}^2/\text{kg}$ under "Annettu", but neither the situation, the question nor the figure gives $\gamma M$ or the Earth's mass. The task gives only h and R, so it reads as if they were enough. The chapter's own tasks (fy5-6) state the Earth's mass each time. Fix: give the value in the situation, e.g. "Gravitaatiovakion ja Maan massan tulo on $\gamma M=398{,}6\cdot10^{12}\,\text{N}\cdot\text{m}^2/\text{kg}$", in all three languages.

## Polish
None.

## Checked
- Own code in SI units: 8 of 8 hand tests agree; all 600 rows and every error value agree.
- `ilman-r` uses h as the orbit radius and `ilman-kaksipii` gives r/v; both match their feedback. The closest error value is 84 % from the answer.
- Principle, formulas, substitution, km/s and min conversions, significant figures (h is least precise) and the reasonableness lines (about 8 km/s, about 1.5 h; rows 7.36–7.72 km/s, 90.6–105 min) are right.
- Figure: R from the Earth's centre, h from the surface to the orbit.
