VERDICT: PASS
CONTENT-HASH: 8018ba8bf0cdd25a

## Blocking

## Polish
- solutions.md (L3-05, Vastaus): $16{,}1\,\text{mm}$ is given with three figures while the next sentence says that $n_1 - n_2 = 0{,}09$ limits the precision, and $a = 0{,}50\,\text{mm}$ has two. Write "noin $16\,\text{mm}$ (laskettu arvo $16{,}1\,\text{mm}$)" or drop the precision sentence.
- solutions.md (L2-03): Kaava ends in $v = c\sin\alpha_\text{r} : n_2$, but Sijoitus goes through $n$ (carried).

## Checked
- Scope: the diff only, judged with the task texts it belongs to.
- All 18 common-mistake values recomputed from the task texts with my own formulas: each is the result of the error its feedback names, and none lies within 5 % of the right answer.
- L1-01, L1-02, L1-03: the wrong angles equal both $90^\circ - \alpha_\text{r}$ and the arccosine, so the feedback naming both causes is right.
- L2-02: $1{,}4142$ as a lower limit rounds up to $1{,}42$; $1{,}41$ would give a critical angle over $45^\circ$. Both values are inside the tolerance.
- L2-10: $L = 100$ gives $4{,}9 \cdot 10^{-7}\,\text{s}$, order $10^{-6}$, and the metres make it a thousand times larger. The corrected feedback is right.
- L3-01: $1{,}353\,\text{m}$ uses the sine instead of the tangent. L3-02: $5001\,\text{ns}$ is the zigzag ray's whole time.
- L3-05: $R_\text{min} = 16{,}06\,\text{mm}$; $32{,}11\,\text{mm}$ comes from the diameter used as $a$.
- answers.py runs. Hash the same at the start and the end.
