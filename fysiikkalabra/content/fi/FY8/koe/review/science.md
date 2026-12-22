VERDICT: PASS
CONTENT-HASH: e53fa767e2890434

## Blocking

## Polish
- k6 d, Hyväksytään myös: $30\,\text{mm}$ is right only as a value computed from the student's own $\mu$; as a plate it gives $1.17\,\text{mSv}$. Optionally add "kun se seuraa omasta $\mu$:n arvosta". The key ($29.5$–$33.3$) also takes $29.5$–$29.9$; in whole millimetres the two agree.
- k3 c: λ for $T_{1/2} = 3{,}0\,\text{min}$ is $0{,}23105\,\text{min}^{-1}$, and the band's upper edge is $0{,}23108$. It is inside, but only just. That is acceptable, because the page has no answer field for an exam.

## Checked
- Delta (B 538) from bc3681c226fddf8d; earlier checks stand. The k6 d "Hyväksytään myös" line now accepts $30\text{–}33\,\text{mm}$ only when it follows from the own $\mu$. That matches part c's accepted $\mu$ ($0.1137 \pm 5\,\%$ gives $29.9$–$33.1\,\text{mm}$, recomputed). The model answer (about $32\,\text{mm}$) is unchanged. The earlier k6 d polish item is resolved.
- **Delta (B 536) from 516da8de4528adf2; earlier checks stand.** Recomputed from the table: $\mu = 0.1137\,\text{mm}^{-1}$, $d = 31.4\,\text{mm}$.
  - k6 d, $30$–$33\,\text{mm}$: this is the spread that part c's accepted $\mu$ ($0.1137 \pm 5\,\%$) gives, $29.9$–$33.1\,\text{mm}$. With the best-fit $\mu$ the yearly dose is $1.17\,\text{mSv}$ at $30\,\text{mm}$ (over the limit), $0.94$ at $32$ and $0.84$ at $33$.
  - k6 d equation detail: $(\dot{H}_0/9)e^{-\mu d}$ and the solved $d$ are right and match the solution.
  - k7 e: the task now asks for the assumption that the rubric scores (1 p).
  - k6 source note: the decree 1034/2018, 14 § (read on Finlex) sets $1\,\text{mSv}$ a year for the public and comparable workers.
  - Hash bc3681c226fddf8d at start and end.
- Delta (B 524) from 588cfd25965186aa, still valid: the k6 d derivation, the rounding up to $32\,\text{mm}$ ($1.05\,\text{mSv}$ at $31\,\text{mm}$), the $35\,\text{mm}$ advice in k6 e, and k5 b (smallest absorbed energy $10{,}2\,\text{eV}$, $122\,\text{nm}$).
- Round 2 (588cfd25965186aa): the k3 c bands, $\lambda = 0{,}218 \pm 6\,\%$ and $N = 30{,}5 \pm 19\,\%$, hold every accepted reading ($T_{1/2} = 3{,}0$–$3{,}3\,\text{min}$).
- The solution's own path also lies inside the bands: $T_{1/2} = 3{,}2$, $\lambda = 0{,}217$, $N \approx 31$.
- The rest of the exam is unchanged since the round-1 full review. In that review one script recomputed every k1–k7 number from the task data, and all agreed with answers.py. Each k1 item has exactly one correct option, the physics and scope were right, and the rubric points add up (practice.py check OK).
