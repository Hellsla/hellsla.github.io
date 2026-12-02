VERDICT: PASS
CONTENT-HASH: a3efa08c7bd22c4d

## Blocking

## Polish
- inquiry.json (siirto, Answer) — the reason for three figures lists every datum except $15\,\text{min}$. That is right under the house rule, because a time span the task sets is exact. Add "the working time $15\,\text{min}$ is exact" so that no student thinks it limits the answer to two figures.
- inquiry.json (siirto, Reasonableness) — "less than a hundredth of the annual limit" is true but very loose: $12.5\,\mu\text{Sv}$ is $6\cdot10^{-4}$ of $20\,\text{mSv}$. "Under a thousandth" is closer.
- assets/sims/fy8/fy8-13/sim.js beam() — the photons fly in a flat 2-D fan at a window of fixed size, so the window flashes fall roughly as $1/r$, not $1/r^2$. The `model` box already says the readings are computed. Adding "the number of dots is not the dose rate" would remove any doubt.
- inquiry.json (tarkistus-2, Reasonableness) — the conclusion that the energy is "slightly higher than that of Cs-137" assumes concrete of the same density. Say so.
- lesson.md (radon pysähdy) — the fraction that decays is $\ln 2\,t/T_{1/2} \approx 1.0\cdot10^{-5}$. The text's $t/T_{1/2}$ gives the same order of magnitude, so this is acceptable as it stands (C).

## Checked
- Round-1 blocker fixed. The siirto data now have three figures ($1.80\,\text{mSv/h}$, $1.00\,\text{m}$, $3.00\,\text{m}$, $12.0\,\text{mm}$, $6.00\,\text{mm}$), the answer is $12.5\,\mu\text{Sv}$ and the stated reason matches the data.
- I recomputed every number in one script with my own formulas and printed them beside lesson-answers.py; all agree. Covered: the sim model values ($10.0$, $4.44$, $2.50$; $10.0$, $5.00$, $1.25\,\mu\text{Sv/h}$), the STUK shares (68 %, 86 %), $\Sigma w_\text{T} = 1$, the 1 Gy heating, the worked example ($1.67\,\text{mGy}$, $33\,\text{mSv}$, $4.0\,\text{mSv}$), Etsi virhe $1.2\,\text{mSv}$, siirto $12.5$ with its mistakes $37.5/25/50/750$, and Tarkista 2 ($2.5$ at $25\,\text{cm}$).
- These values match their sources: ICRP 103 $w_\text{R}$ and $w_\text{T}$; STUK-A263; radon $94$, $300$ and $200\,\text{Bq/m}^3$ (1044/2018); the dose limits $20$ and $1\,\text{mSv}$ (859/2018); Rn-222 $3.82\,\text{d}$; the half-value thicknesses for Cs-137 (lead ≈ $5.5\,\text{mm}$, concrete ≈ $4\,\text{cm}$).
- The bar chart is to scale (63.5 px/mSv: 4.0, 1.1, 0.8). The lead curve matches $40\cdot2^{-d/6}$. The concrete graph starts at 80 and reaches 40 at $5.0\,\text{cm}$, as the screenshot shows.
- sim.js computes $\dot H = 40/r^2\cdot2^{-x/6}$ and $H = \dot H t/60$. The model box states its limits (no air attenuation, no build-up, no background).
- koe-1 and koe-2 lock the right variables, the slider steps reach every listed value, and simState gives `r`, `x` and `Hdot`.
- Each choice item (kertaus, ennuste 1–3, virhe, tarkistus-1) has exactly one correct option, and every distractor's feedback is correct.
- The conditions are stated where each law is used: the inverse-square law (small source, little air attenuation) and the half-value model (scattered photons, safety margin).
- The model answers, the exit ticket and the summary agree with the theory. The content stays inside FY8's scope.
