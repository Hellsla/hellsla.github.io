VERDICT: PASS
CONTENT-HASH: df1cda444d7fbafe

## Blocking

## Polish
- lesson.md:150 — "the ratio $N_0/N$ must be greater than $1$" reads like an extra requirement, but it follows from $N \le N_0$, and at $t = 0$ the ratio is exactly $1$. — Optional: "the ratio $N_0/N$ is always at least $1$, because nuclei only decrease".

## Checked
- New subsection "Time from the decay law" (lesson.md:141–150). The derivation is correct: divide by $N_0$, then take ln with $\ln(a^b) = b\ln a$, which gives $\ln(N/N_0) = -(t/T_{1/2})\ln 2$ and so $t = T_{1/2}\ln(N_0/N)/\ln 2$. The sign handling is right.
- Python round trip: with $T_{1/2} = 8.02\,\text{d}$ and $t = 20.0\,\text{d}$, the formula gives back $20.0\,\text{d}$ in both sign forms.
- Replacing the ratio with $A_0/A$ (because $A = \lambda N$ with constant $\lambda$) or with $m_0/m$ (because $m \propto N$) is valid. The same-unit condition for $T_{1/2}$ and $t$ is stated.
- Within FY8 scope: the scope notes already include ln and $e^{-\lambda t}$, and so does the lesson. Solved symbolically. Agrees with the Finnish version and the rest of the lesson.
- Hash checked at the start and at the end: unchanged.
