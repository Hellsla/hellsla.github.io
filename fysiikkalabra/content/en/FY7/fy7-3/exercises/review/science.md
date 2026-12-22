VERDICT: PASS
CONTENT-HASH: 1fc97968f49167cd

## Blocking

## Polish
- solutions.md:223 (L3-04 Answer) — the table's angles have three significant figures (17.5°), so "and the angles" is not the reason for two — name the height 4.0 cm and the currents (1.0 A) instead.
- solutions.md:275 (L2-09) — the drawn fit has the intercept 0.035 mT, so the line passes through the origin only approximately — write "approximately through the origin".

## Checked
- L2-05: the slope is $k$ in the task (parts a and b) and in the solution's Principle, Reading the graph, Formula and Conversions; no slope symbol $A$ is left. The $A$ that remains in the set is the wire's cross-section in L3-05, or the ampere.
- $k = \mu_0 N/l$ and $\mu_0 = kl:N$ are correct for a long coil. The packet's English brief is empty, so the notation was compared with the Finnish brief, which uses $k$; L2-09 uses $k$ too.
- Recomputed L2-05 by least squares: $k = 2.512\,\text{mT/A}$, intercept 0.059 mT, $\mu_0 = 1.256\,\mu\text{Vs/(Am)}$; the solution's 2.51 and 1.26 and the ±4 % range agree.
- Data, answer, unit and tolerance of L2-05 are unchanged by the diff; in answers.py only a comment changed, and the file runs with its asserts passing.
- Hash identical at the start and the end.
