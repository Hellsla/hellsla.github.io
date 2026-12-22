VERDICT: PASS
CONTENT-HASH: 516da8de4528adf2

## Blocking

## Polish
- k3 c: λ for $T_{1/2} = 3{,}0\,\text{min}$ is $0{,}23105\,\text{min}^{-1}$, and the band's upper edge is $0{,}23108$. It is inside, but only just. That is acceptable, because the page has no answer field for an exam.
- k6 d: Hyväksytään myös accepts $29$–$33\,\text{mm}$, but the key's band is $29{,}5$–$33{,}3$. The lower end could be $30$.
- k6 d, equation criterion: $\dot{H}_0$ there means the unshielded rate at $3{,}0\,\text{m}$; the solution writes it $\dot{H}_0/9$.

## Checked
- **Delta (B 524) from 588cfd25965186aa; earlier checks stand.** The hash was 516da8de4528adf2 at the start and at the end. Recomputed in a separate script:
  - k6 d formula: $e^{\mu d} = (\dot{H}_0/9)/\dot{H}$ is right and leads to the last row.
  - k6 d value: $d = 31{,}4\,\text{mm}$ ($31{,}3$ with $\mu = 0{,}114$). The yearly dose is $1{,}05\,\text{mSv}$ at $31\,\text{mm}$ and $0{,}94\,\text{mSv}$ at $32\,\text{mm}$, so rounding up is needed and $32$ keeps the limit.
  - Key $31{,}4 \pm 6\,\%$ is $29{,}5$–$33{,}3$: both $31$ and $32$ are accepted, as the criterion says.
  - k6 e: $32\,\text{mm}$ is outside $0$–$24\,\text{mm}$, so it is extrapolation; the $35\,\text{mm}$ advice still fits.
  - k5 b: only photons matching a transition are absorbed; the smallest is $10{,}2\,\text{eV}$, $122\,\text{nm}$. It agrees with Periaate and the criterion.
- Earlier full review (round 2, 588cfd25965186aa). Since round 1 (92945597f4b61392), only three things changed:
  - The k3 c λ tolerance went from 0,05 to 0,06.
  - The k3 c N tolerance went from 0,17 to 0,19.
  - The bracket about an answer field was removed from Hyväksytään myös.
- **The new bands.** λ is $0{,}218 \pm 6\,\%$, which is $0{,}2049$–$0{,}2311\,\text{min}^{-1}$. N is $30{,}5 \pm 19\,\%$, which is $24{,}7$–$36{,}3$. For the accepted readings, with $N_0 = 800$ or $803$:
  - $T_{1/2} = 3{,}0$–$3{,}3\,\text{min}$: $\lambda = 0{,}231$–$0{,}210$, $N = 25{,}0$–$34{,}4$. All inside.
  - Hyväksytään myös gives $\lambda = 0{,}21$–$0{,}23$, so $N = 25{,}4$–$34{,}4$ and its stated $N = 26$–$35$. All inside both bands.
- The edited Hyväksytään myös line no longer describes an answer field the exam does not have. It agrees with the fits: the ln-fit gives $\lambda = 0{,}2180$, $N_0 = 802$ and $N(15) = 30{,}5$.
- The solution's own path also lies inside the bands: $T_{1/2} = 3{,}2$, $\lambda = 0{,}217$, $N \approx 31$.
- The rest of the exam is unchanged since the round-1 full review. In that review one script recomputed every k1–k7 number from the task data, and all agreed with answers.py. Each k1 item has exactly one correct option, the physics and scope were right, and the rubric points add up (practice.py check OK).
