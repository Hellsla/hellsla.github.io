VERDICT: FAIL
CONTENT-HASH: a02825ac6343b154

## Blocking
- exercises/solutions.md:247 (fy1-4-L2-09 c) — **A**. With the new line value $T_1 = 7{,}3\,{}^\circ\text{C}$, the model gives at 10 o'clock $7{,}3 + 1{,}517 \cdot 4 = 13{,}37 \approx 13{,}4\,{}^\circ\text{C}$, not $13{,}3\,{}^\circ\text{C}$. The value $13{,}3$ is left over from the old $T_1 = 7{,}2$. The four deviations are then all $0{,}1\,{}^\circ\text{C}$ (6, 8, 10 and 12 o'clock). — Fix: write $13{,}4\,{}^\circ\text{C}$ and "ero on enintään $0{,}1\,{}^\circ\text{C}$". Make the same change in the en and fi-easy solutions if they copy the number.

## Polish
- exercises.json fy1-4-L2-02 — The data imply $s \approx 0{,}5\,\text{m}$ at $t = 0$, which conflicts with calling $s$ the "kulkema matka". The answer $6{,}9\,\text{m}$ is what the fitted line gives, and the task asks for that, so this is not an error. Optional fix: call $s$ "paikka" or "etäisyys lähtöviivasta", or say the timing started after the cart was already moving.
- solutions.md fy1-4-L3-05 Järkevyys — The step "hajonta muutama prosentti … joten 16 % on järkevä" does not show why 16 % follows. A real check: a scatter of about $\pm 0{,}2\,\text{m}$ at both ends over a rise of $2{,}9\,\text{m}$ moves the slope by about $0{,}4/2{,}9 \approx 14\,\%$, which is close to 16 %.

## Checked
- I recomputed every changed answer in one script with my own least-squares fit, and answers.py agrees:
  - L2-02: $s = 0{,}794t + 0{,}52$ gives $6{,}87 \to 6{,}9\,\text{m}$. The solution's line points $(1{,}0;\ 1{,}31)$ and $(6{,}0;\ 5{,}29)$ round to $1{,}3$ and $5{,}3$, which gives $k = 0{,}80\,\text{m/s}$. Tolerance 0,06 accepts $6{,}5\ldots7{,}3\,\text{m}$, as the solution says.
  - L3-05: $k_\text{max} = 0{,}58$ and $k_\text{min} = 0{,}42\,\text{m/s}$, mean $0{,}50$, $\Delta k = 0{,}080$, 16 %. Least squares gives $0{,}51\,\text{m/s}$, inside the interval. Each bounding line has measurement points on both sides, as the task states.
  - L2-09: the fit to 6–12 h is $T = 1{,}52t - 1{,}83$. Its line points $(6;\ 7{,}29)$ and $(12;\ 16{,}41)$ give $k = 1{,}517\,{}^\circ\text{C/h}$. Model values at 8, 16 and 0 h: $10{,}3$, $22{,}5$ and $-1{,}8\,{}^\circ\text{C}$, all correct.
- L3-05: the task, Kysytty, Kaava, answer and kind now agree; the pupil-error framing was removed consistently. "Ei takaa" and "arvioitu rajaus" are kept, as the guardrails ask.
- L2-09 a): the points are now drawn separately with no curve through them. This agrees with the brief's Tiivistelmä.
- L2-03: "virhe" became "epävarmuus". The term is right and the numbers are unchanged.
- The hash was the same at the start and the end.
