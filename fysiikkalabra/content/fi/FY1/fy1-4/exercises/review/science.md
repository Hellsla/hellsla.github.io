VERDICT: PASS
CONTENT-HASH: bac786d3ecac9b5c

## Blocking

## Polish
- exercises.json fy1-4-L2-02 — The data imply $s \approx 0{,}5\,\text{m}$ at $t = 0$, which conflicts with calling $s$ the "kulkema matka". The answer is what the fitted line gives, so this is not an error. Optional fix: call $s$ "paikka" or "etäisyys lähtöviivasta".
- exercises.json fy1-4-L3-05 — The given steeper line ($s = 0{,}58t - 0{,}03$) is not quite at the band's edge: the point at $2{,}0\,\text{s}$ lies $0{,}27\,\text{m}$ above it and the point at $5{,}0\,\text{s}$ $0{,}27\,\text{m}$ below it. It still has points on both sides, as the task says. This is not an error.

## Checked
- I recomputed every changed answer in one script with my own least-squares fits, and they match answers.py and exercises.json:
  - L2-02: $s = 0{,}794t + 0{,}52$ gives $6{,}87 \to 6{,}9\,\text{m}$. The line points $(1{,}0;\ 1{,}31)$ and $(6{,}0;\ 5{,}29)$ round to $1{,}3$ and $5{,}3$, so $k = 0{,}80\,\text{m/s}$. Tolerance 0,06 gives $6{,}49\ldots7{,}31\,\text{m}$, which matches the solution's $6{,}5\ldots7{,}3\,\text{m}$.
  - L3-05: $k_\text{max} = 0{,}58$ and $k_\text{min} = 0{,}42\,\text{m/s}$, mean $0{,}50$, $\Delta k = 0{,}080$, 16 %. The least-squares slope $0{,}51\,\text{m/s}$ lies inside $0{,}42\ldots0{,}58$. Each given line has measurement points on both sides.
  - L2-09: the fit is $T = 1{,}52t - 1{,}83$; the line points are $7{,}29 \to 7{,}3$ and $16{,}41 \to 16{,}4$, so $k = 1{,}517\,{}^\circ\text{C/h}$.
- L2-09 model values: $10{,}33$, $13{,}37$, $22{,}47$ and $-1{,}80\,{}^\circ\text{C}$. The solutions give $10{,}3$, $13{,}4$, $22{,}5$ and $-1{,}8$. My earlier Blocking item (13,3) is fixed in fi, en and fi-easy, and the differences are now at most $0{,}1\,{}^\circ\text{C}$.
- L3-05 Järkevyys is now a real check: a band about $0{,}4\,\text{m}$ wide over a rise of $2{,}75\,\text{m}$ is about 15 %, close to 16 %. "Ei takaa" and "arvioitu rajaus" are kept, as the guardrails ask.
- L2-02 and L2-09 now fit the line and read two far-apart points from it, not from measurement points. This follows the brief and the guardrails.
- L2-09 a): the points are marked separately with no curve through them.
- The hash was the same at the start and the end.
