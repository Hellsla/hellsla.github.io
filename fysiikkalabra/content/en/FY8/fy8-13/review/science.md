VERDICT: FAIL
CONTENT-HASH: 3fe0b0b7148d9f04

## Blocking
- inquiry.json:283-285, 309 (siirto) — **A**. The solution says the answer has three figures because the distance and thickness ratios are "exact numbers". They are not: $1.0\,\text{m}$, $3.0\,\text{m}$, $12\,\text{mm}$ and $6.0\,\text{mm}$ are two-figure data. A student who correctly enters $13\,\mu\text{Sv}$ is 4 % off, outside the relative tolerance 0.02, and is marked wrong. — Fix: give the data with three figures ($1.00\,\text{m}$, $3.00\,\text{m}$, $12.0\,\text{mm}$, $6.00\,\text{mm}$), or make the answer 13 with a tolerance of at least 0.04. Correct the stated reason to match.

## Polish
- inquiry.json:309 (siirto, Reasonableness) — "less than a hundredth of the 20 mSv limit" is very loose: the ratio is $6\cdot10^{-4}$. Say "under a thousandth".
- assets/sims/fy8/fy8-13/sim.js:128-147 — photons fly in a 2-D fan at a fixed-size window, so the window flashes fall roughly as $1/r$, not $1/r^2$. Add to `model` that the photon count is not the dose rate.
- lesson.md:181 — the decayed fraction is $\ln2\, t/T_{1/2} \approx 1.0\cdot10^{-5}$. The text's $t/T_{1/2}$ gives the same order of magnitude, so this is acceptable (C).
- tarkistus-2 solution — the "slightly higher energy than Cs-137" inference assumes concrete of the same density. Say so.

## Checked
- All lesson-answers.py values recomputed in one script with my own formulas: sim model, STUK shares, $\Sigma w_\text{T}=1$, 1 Gy heating, worked example 4.0 mSv, Etsi virhe 1.2 mSv, siirto 12.5 and its mistakes 37.5/25/50/750, Tarkista 2. All agree.
- ICRP 103 $w_\text{R}$ and $w_\text{T}$; STUK-A263 figures; radon 94, 300 and 200 Bq/m³; dose limits 20 and 1 mSv. All correct.
- Cs-137 half-value thicknesses from μ/ρ: lead 5.5 mm, concrete 3.9 cm. They match the text.
- Bar chart to scale; lead curve, 1/4/9 figure and concrete graph (80 → 40 at 5.0 cm) correct. The dosimeter photo shows 4.45 CPS, as the caption says.
- sim.js implements $\dot H$, the transmission and $H=\dot H t$; the model box states its limits.
- koe-1 and koe-2: slider steps reach every listed value, the locked variables isolate r and x, and simState gives `Hdot`.
- Every choice item has exactly one correct option; the distractor feedback is correct.
- Model answers and the exit ticket agree with the theory; scope is inside FY8.
