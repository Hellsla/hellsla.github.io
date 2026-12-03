VERDICT: PASS
CONTENT-HASH: 56dfbabe27d119b0

## Blocking

## Polish
- lesson.md:150 — "suhteen $N_0/N$ on oltava suurempi kuin $1$" reads like an extra condition, but it follows from $N \le N_0$. The sentence is not wrong, and at $t = 0$ the ratio is exactly $1$. — Optional: "suhde $N_0/N$ on aina vähintään $1$, koska ytimiä vain vähenee".

## Checked
- New subsection "Aika hajoamislaista" (lesson.md:141–150). Each step of the derivation is right. Dividing by $N_0$, then $\ln(a^b) = b\ln a$, gives $\ln(N/N_0) = (t/T_{1/2})\ln\tfrac12 = -(t/T_{1/2})\ln 2$, so $t = T_{1/2}\ln(N_0/N)/\ln 2$. The sign flip from $\ln(N/N_0)$ to $\ln(N_0/N)$ is right.
- Numerical round trip in Python: $T_{1/2} = 8{,}02\,\text{d}$ and $t = 20{,}0\,\text{d}$ give $N_0/N = 2^{t/T_{1/2}}$, and the new formula returns $20{,}0\,\text{d}$. Both sign forms agree.
- Activity ($A \propto N$, because $A = \lambda N$ with $\lambda$ constant) and mass ($m \propto N$, as the paragraph above says): replacing the ratio is valid for both. "Same unit for $T_{1/2}$ and $t$" is the right condition for the ratio $t/T_{1/2}$.
- Scope: ln and $e^{-\lambda t}$ are already in FY8's scope notes and in the lesson ($\lambda = \ln 2/T_{1/2}$). The derivation starts from the decay law and solves in symbols, as the house rules require. There is no contradiction with the worked example, the exercises' approach or the glossary.
- Hash checked at the start and at the end: unchanged.
