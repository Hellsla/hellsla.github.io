VERDICT: PASS
CONTENT-HASH: 5e14cfdc65bf0e28

## Blocking

## Polish
- solutions.md:205 (L3-04 Vastaus) — the table's angles have three significant figures (17,5°), so "kuten … kulmat" is not the reason for two — name the height 4,0 cm and the currents (1,0 A) instead.
- solutions.md:255 (L2-09) — the drawn fit has the intercept 0,035 mT, so the line passes the origin only approximately — write "likimain origosta".
- solutions.md:70 (L1-08 Kaava) — the last row is a tautology (carried) — simplify it to $\dfrac{2\pi r N}{l}$.
- solutions.md:85 (L1-09 Arvio päässä) — "noin $10^{-3}\ldots10^{-2}$" is vaguer than needed (carried) — use $\mu_0 \approx 1{,}3\cdot10^{-6}$, which gives $5\cdot10^{-3}\,\text{T}$.

## Checked
- L2-05: the slope is $k$ in the task (parts a and b) and in the solution's Periaate, Kuvaajan lukeminen, Kaava and Muunnokset; no slope symbol $A$ is left. The $A$ that remains in the set is the wire's cross-section in L3-05, or the ampere.
- $k = \mu_0 N/l$ and $\mu_0 = kl:N$ are the brief's own symbols and relation; L2-09 uses $k$ the same way. The rename also removes the clash with the unit A.
- Recomputed L2-05 by least squares: $k = 2{,}512\,\text{mT/A}$, intercept 0,059 mT, $\mu_0 = 1{,}256\,\mu\text{Vs/(Am)}$; the solution's 2,51 and 1,26 and the ±4 % range agree.
- Data, answer, unit and tolerance of L2-05 are unchanged by the diff; in answers.py only a comment changed, and the file runs with its asserts passing.
- Hash identical at the start and the end.
