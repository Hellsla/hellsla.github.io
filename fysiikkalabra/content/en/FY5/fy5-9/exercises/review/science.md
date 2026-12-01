VERDICT: PASS
CONTENT-HASH: b8ddb2da9bed5014

## Blocking

## Polish

## Checked
- Hash b8ddb2da9bed5014 at the start and at the end (`reviews.py hash fy5-9 --lang en --exercises`).
- The diff is in solutions.md only. Inline "Formula" chains became `aligned` blocks that derive from the basic law (the packet's diff shows them with the line breaks collapsed; I read the source). Some long paragraphs were split. Given, Substitution and Answer lines and all numbers are unchanged, and exercises.json and answers.py are unchanged.
- Every new aligned block is algebraically right and ends in the formula its substitution uses: f = (1/2pi)sqrt(k/m); l = gT^2/(4pi^2); m2 = (T2/T1)^2 m1 = 4m1, Delta m = 3m1; v_max = A sqrt(k/m); T_Mars = T_E sqrt(g_E/g_Mars); v = sqrt(k/m (A^2 - x^2)); k = m_p g/Delta x, T = 2pi sqrt(m Delta x/(m_p g)); Delta t = t(1 - sqrt(l/(l+Delta l))); g = 4pi^2/a; k = 4pi^2/a with m0 = b/a; L3-05 t = T/4, h = l(1 - cos alpha0), v = sqrt(2gh), v_h = A sqrt(g/l); v_max = 2pi A/T.
- Recomputed with my own formulas in one script: 3.183 Hz, 0.5591 m, 0.6325 m/s, 3.252 s, 1.732 m/s, k = 26 160 N/m, T = 1.390 s, 21.7 s, 9.772 m/s^2, 20.14 N/m, a = 1.570 s^2/kg, k = 25.15 N/m (the solution's 25.14 comes from the rounded slope; the answer is 25.1 either way), m0 = 0.0210 kg, 0.471 m/s, 0.549 s, 0.598 m/s. All agree with the solutions.
- The split Principle, Model answer, Reading the graph and Reasonableness paragraphs keep every causal step and condition (small swings, no damping, the weight shifting the equilibrium, sin alpha ~ alpha).
