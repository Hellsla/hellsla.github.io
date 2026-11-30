VERDICT: PASS
CONTENT-HASH: 241a1334d83c622e

## Blocking

## Polish
- lesson.md:131 — "Merkintä ln" and "noin 2,718" are plain text. Elsewhere the lesson writes $\ln$ in LaTeX. — Optional: "Merkintä $\ln$ …", "Neperin lukua $e \approx 2{,}718$". The second also ties the number to the $e$ in $e^{-\lambda T_{1/2}}$ on the same line.
- lesson.md:150 — "Suhteen $N_0/N$ on oltava suurempi kuin $1$" follows from $N \le N_0$, and at $t = 0$ the ratio is exactly $1$. — Optional: "Suhde $N_0/N$ on aina vähintään $1$."

## Checked
- The new sentence explaining ln (lesson.md:131) is right: ln is the natural logarithm, the inverse of raising $e \approx 2{,}718$ to a power (Python: $e = 2{,}71828$). It is consistent with $e^{-\lambda T_{1/2}} = \tfrac12 \Leftrightarrow \lambda T_{1/2} = \ln 2$.
- New subsection "Aika hajoamislaista" (lesson.md:141–150). The derivation is identical to the Finnish one and correct: $t = T_{1/2}\ln(N_0/N)/\ln 2$, and the sign step $\ln\tfrac12 = -\ln 2$ is right. A Python round trip ($T_{1/2} = 8{,}02\,\text{d}$, $t = 20{,}0\,\text{d}$) gives back $t$.
- The replacements $A_0/A$ and $m_0/m$ are valid ($A = \lambda N$, $m \propto N$). The same-unit condition is stated.
- Within FY8 scope. Solved symbolically. Agrees with the fi version and the rest of the lesson.
- Hash checked at the start and at the end: unchanged.
