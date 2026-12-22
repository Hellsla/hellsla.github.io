VERDICT: FAIL
CONTENT-HASH: ddf7009ad96423dd

## Blocking
- tasks.json:793 (fy8-k6 c) — B, unstated condition: the new sentence gives the law as $R = R_0 e^{-\mu d}$, but the task text defines $R$ as the measured pulse rate, background included (the table row $R$). The law holds only for the net rate, as part a requires and solution b states. Used with the table's $R$ it gives $\mu = 0.110\,\text{mm}^{-1}$, which the solutions list as a common mistake; the net rate gives $0.1137$. — Fix: say what $R$ is: "…heikennyslain $R = R_0 e^{-\mu d}$ vakio, missä $R$ on nettopulssinopeus".

## Polish
- tasks.json:793 (fy8-k6 c): the law now stands in view of part b, which gives points for finding that the attenuation is exponential and for choosing $\ln R$. If part b should still test that, leave the formula out of c and keep only the chapter reference. For the teacher and the pedagogy review to decide.

## Checked
- Delta review from e53fa767e2890434 (the version on main): every changed line of tasks.json and solutions.md was judged; the rest of the exam was not reviewed again and the earlier checks stand.
- "yksivärinen" (k1 a) and "energia-aukko" (k2 d, solution and criterion) keep the physics. "Energia-aukko" is the term of fy8-6.
- k6 c otherwise: $\mu$ and the law's name match fy8-12, which teaches $I = I_0 e^{-\mu d}$. Own fit to the net rates: $\mu = 0.1137\,\text{mm}^{-1}$, $d_{1/2} = 6.10\,\text{mm}$, and for part d $31.4\,\text{mm}$. The answers are unchanged and right.
- k5 b, also changed: visible photons $1.7$–$3.3\,\text{eV}$ (was $1.8$–$3.1$) agrees with fy8-2, fy8-3 and fy8-12, and is still far below $10.2\,\text{eV}$ ($122\,\text{nm}$).
- practice.py check: OK, 7 tasks, 120 points.
- The hash was the same at the start and at the end.
