VERDICT: PASS
CONTENT-HASH: c7e623970704024a

## Blocking

## Polish
- assets/sims/fy8/fy8-9/sim.js:67 — In koe-2 and koe-3 the time $t$ is locked, but Start still runs it (the click handler ignores the lock), so $N$ can be recorded at $t \ne T_{1/2}$ while the box says "time t (fixed)". — Ignore Start while `t` is locked.
- inquiry.json tarkistus-2 — $720$ and $360\,\text{kBq}$ fall between gridlines. Reading 700 gives about $5.2\,\text{h}$, still inside the tolerance. — Optional: put $A_0$ on a gridline.
- inquiry.json sovitus, Reasonableness — the net half (188) is compared with gross counts (about 193 gross), which still gives about $70\,\text{s}$. — Optional: compare $188 + 5$.

## Checked
- One script recomputed: worked example $0.17754$ → $97.6\,\text{MBq}$; Tc-99m $\lambda = 3.20\cdot10^{-5}\,\tfrac{1}{\text{s}}$; Find the error $4.33$ vs $6.24\cdot10^{10}$ (31 %); tarkistus-3 ratio ≈ 43 900, about 1460 half-lives, 97.7 % of the Cs left; exit ticket $\tfrac18$.
- My own least-squares fit to the Pa table: $A = 376.6$, $C = 0.010127$, $B = 5.54$, $T_{1/2} = 68.45\,\text{s}$; mistake values: $1/C = 98.7$, 71.8 without $B$. The table equals the generator's output. Ba fit: $C = 0.004564$, $B = 4.77$, $T_{1/2} = 151.9\,\text{s}$.
- The sim's mulberry32 in Node and the Python copy match for series 1–5. Koe-1: 1600/792/399/208; koe-2: 7, 12, 13, 7, 10; koe-3: 783–815 (0.489–0.509). Every feedback and model answer agrees, and `simState` gives `N` and `frac`.
- Sim model: memoryless, independent lifetimes; the model box says there is no background, no detector and the daughter is stable. The setups isolate $t$ or the series.
- Figures to scale: kuvaaja (1/2, 1/4, 1/8), sovitus (points, curve, $B$), aktiivisuus ($5.0\,\text{h}$; 180 kBq at 10 h).
- Half-life table agrees with NuDat.
- Exactly one correct option in every choice item, and each distractor's feedback is correct.
- Guardrail wording for the fit, the environment and the GM background: fine.
- Hash unchanged from start to end.
