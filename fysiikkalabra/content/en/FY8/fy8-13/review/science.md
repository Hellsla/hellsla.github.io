VERDICT: PASS
CONTENT-HASH: 5d7c13396d5778dd
SCOPE: delta numbers,teacher-figure from a428fc6abaefe6a4 base 9a71a93

## Blocking

## Polish
- inquiry.json (siirto, Answer) — the reason for three figures omits $15\,\text{min}$. Add "the working time is exact".
- inquiry.json (siirto, Reasonableness) — "less than a hundredth" of the limit is loose: $12.5\,\mu\text{Sv}$ is $6\cdot10^{-4}$ of $20\,\text{mSv}$. Write "under a thousandth".
- sim.js beam() — the photons fly in a flat 2-D fan at a window of fixed size, so the window flashes fall roughly as $1/r$. Add "the number of dots is not the dose rate" to the `model` box.
- inquiry.json (ennuste-2, third distractor's feedback) — "photons of the same energy" assumes a monoenergetic source, which the `model` box never states. Add "single-energy" there.
- inquiry.json (tarkistus-2, Reasonableness) — "slightly higher energy than Cs-137" assumes concrete of the same density. Say so.

## Checked
- **Delta (B 536) from a428fc6abaefe6a4; earlier checks stand.** Only the source of the dose limits in lesson.md changed. The decree 1034/2018 (read on Finlex) sets $20\,\text{mSv}$ a year for a radiation worker in 13 § and $1\,\text{mSv}$ a year for the public in 14 §, both as effective dose, so the citation is right. No number changed. Hash 5d7c13396d5778dd at start and end.
- The hash was the same at the start and at the end.
- One script recomputed every number with my own formulas, and all agree:
  - the sim values ($40/10/4.44/2.50$; $40/20/10/5/1.25\,\mu\text{Sv/h}$)
  - the STUK shares (68 %, 86 %), $\Sigma w_\text{T}=1$ and the heating from 1 Gy
  - the radon fraction per breath ($1.5\cdot10^{-5}$)
  - the worked example ($1.67\,\text{mGy}$, $33$, $4.0\,\text{mSv}$)
  - the pysähdy ($0.5$), virhe ($1.2$) and siirto ($12.5$, with mistake values $37.5/25/50/750$)
  - tarkistus-2 ($2.5$ at $25\,\text{cm}$)
- The values match their sources: ICRP 103, STUK-A263, the radon values $94/300/200$ (1044/2018) and the limits $20$ and $1\,\text{mSv}$ (1034/2018). The Cs-137 half-value thicknesses I computed (lead $5.3\,\text{mm}$, concrete $3.8\,\text{cm}$) agree with the text.
- The figures are to scale: bars at 63.5 px/mSv, the lead curve follows $40\cdot2^{-d/6}$, and the concrete graph goes from 80 to 40 at $5.0\,\text{cm}$.
- The changed sim.js computes $\dot H=40/r^2\cdot2^{-x/6}$ and $H=\dot H t/60$, the same as the `calc` box. Its limits are stated. The English controls match `howto`.
- koe-1 and koe-2 lock the right variables, the slider steps reach every listed value, and simState gives `r`, `x` and `Hdot`.
- Every choice item has exactly one correct option, and every distractor's feedback is right.
- Each law's conditions are stated where it is used (inverse-square law, half-value model). The mechanisms are right: the stack effect and the radon decay products.
- The model answers, exit ticket and summary agree with the theory, within FY8 scope.
