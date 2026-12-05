VERDICT: PASS
CONTENT-HASH: 1b86b1459e16feed
SCOPE: delta added-exercise from 25cfa08f80d55b04 base a8afc1694213

## Blocking

## Polish
- solutions.md:255 — "a drop of about two seconds (about $20\,\text{m}$)": the height needs $s = \tfrac12 g t^2$ (or the area under the $(t,v)$ graph). FY1 keeps motion at $v = gt$. The number is right (19.6 m) but it is not derived. — Drop the height or say "(a high bridge)".

## Checked
- Recomputed: $v = gt = 9.81 \cdot 2.0 = 19.62\,\text{m/s}$, mantissa 1.96, so $10^{1}\,\text{m/s}$. This is the one correct option. 70.6 km/h is right.
- R1: the mantissa 1.96 is outside 2.5…3.5. R2: 19.1…20.5 m/s is $10^{1}$ at both ends. answers.py asserts this and runs.
- Each wrong option has a nameable error, and its number is right: $t/g = 0.20$ → $10^{-1}$; $g$ dropped, $v = t = 2$ → $10^{0}$; the cm/s value 1962 read as m/s → $10^{3}$, which is 3600 km/h, faster than sound (343 m/s).
- The model's conditions are in the task: from rest, air resistance ignored. $g = 9.81\,\text{m/s}^2$ (MAFY), in m/s².
- The solution states $v = gt$ in symbols before substituting. No conversion is needed, as it says.
- The options fit 360 px.
- Hash with --exercises --lang en at the start and the end: 1b86b1459e16feed.
