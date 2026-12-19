VERDICT: PASS
CONTENT-HASH: c6571058d8294089

## Blocking

## Polish
- assets/sims/fy8/fy8-9/sim.js:40 — Still open from round 1: in koe-2 and koe-3 the time $t$ is locked, but Start still runs it (the click handler ignores the lock), so $N$ can be recorded at $t \ne T_{1/2}$ while the box says "time t (fixed)". — Ignore Start while `t` is locked.
- inquiry.json tarkistus-2 — $720$ and $360\,\text{kBq}$ fall between gridlines. Reading 700 gives about $5.2\,\text{h}$, still inside the tolerance. — Optional: put $A_0$ on a gridline.
- inquiry.json sovitus, Reasonableness — the net half (188) is compared with gross counts (about 193 gross), which still gives about $70\,\text{s}$. — Optional: compare $188 + 5$.

## Checked
- Delta (inquiry.json, the sim's `calc` box): the new wording "every nucleus that has not yet decayed decays in the next short interval $\Delta t$ with the probability $\lambda \Delta t$, however long it has survived" is correct. For $\tau = -\tfrac{T_{1/2}}{\ln 2}\ln u$ the lifetime is exponential, so $P(\tau \le t+\Delta t \mid \tau > t) = 1 - e^{-\lambda\Delta t} \approx \lambda\Delta t$ for short $\Delta t$, whatever $t$ is. This conditional form fixes the old unconditional wording, which was loose.
- It agrees with the `model` box (same probability per unit time regardless of age), with the glossary's hajoamisvakio ("does not depend on the age of the nucleus") and with sim.js line 70 (the inverse-CDF draw, $N$ = count of $\tau > t$).
- The rest is unchanged since the round-1 full review (all numbers recomputed then; see the previous report).
- Hash `c6571058d8294089` unchanged from start to end.
