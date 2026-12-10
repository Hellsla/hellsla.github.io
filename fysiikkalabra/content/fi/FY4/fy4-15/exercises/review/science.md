VERDICT: PASS
CONTENT-HASH: a0231a4da0af5ae3
SCOPE: delta added-exercise from 6f58dd7af67209e9 base 7c23a78e2fbb

## Blocking

## Polish
- content/fi/FY4/fy4-15/exercises/solutions.md (L2-11) — the lesson names the undisturbed wind's power $P_\text{tuuli}$. Writing $P_\text{tuuli} = \tfrac12\rho A v^3$ would keep it apart from the electric power $P$.

## Checked
- Round 1 blocker fixed: the Järkevyys line now says "tavallisesti noin $0{,}4\ldots0{,}5$". This agrees with the lesson's $45\,\%$ example and stays below the Betz limit of about $0{,}59$.
- The $10^{2}$ option and the last reason now say $\tfrac12\rho A v^2 \approx 125\,\text{N}$ is a force. The unit check holds: $\text{kg/m}^3 \cdot \text{m}^2 \cdot \text{m}^2/\text{s}^2 = \text{N}$. The mass per second is $\rho A v$. The glossary term liike-energia is used.
- Recomputed: $v = 13{,}89\,\text{m/s}$ and $P = 1{,}73\cdot10^{3}\,\text{W}$, so $10^{3}\,\text{W}$. Over $45\ldots55\,\text{km/h}$ the power is $1{,}26\ldots2{,}30\cdot10^{3}\,\text{W}$, the same decade. The mental estimate $1{,}77\cdot10^{3}$ is consistent.
- Wrong options: $8{,}96\,\text{W}$ ($10^{1}$), $124$ ($10^{2}$), and unconverted km/h $8{,}06\cdot10^{4}\,\text{W}$ ($10^{5}$, with $3{,}6^3 = 46{,}7$). Exactly one option and exactly one reason are correct.
- answers.py runs, and its asserts hold.
- Hash a0231a4da0af5ae3 at start and end.
