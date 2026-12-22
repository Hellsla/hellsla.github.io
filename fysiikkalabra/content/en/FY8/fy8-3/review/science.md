VERDICT: PASS
CONTENT-HASH: 85dd2ba51d0cfa7f

## Blocking

## Polish
- assets/sims/fy8/fy8-3/sim.js:1007 — `region()` calls 700–750 nm visible, but the visible zone of the strip ends at 700 nm. No transition in the sim lands in that gap, so nothing misleads today. A shared limit for both would keep them from drifting apart — optional.
- lesson.md:113 — "about $10^{-8}\,\text{s}$" is typical for allowed transitions only. That is fine at this level (C). Optionally say "typically".

## Checked
- Recomputed every lesson and inquiry number in one script with my own formulas, and all agree. Balmer 656.5/486.3/434.2/410.3 nm (and 397.1/389.0), steps 170/52/24 nm. Series ranges 91.2–122, 365–656 and 821–1876 nm. hc = 1240 eV nm. Worked example 1.8889 eV → 3.0260e-19 J → 6.5647e-7 m. Misconception 1459 nm, 4→1 97 nm, 4→3 1876 nm.
- Numeric tasks: siirto hf = 1.8902 eV, E_k = 1.04 eV, mistakes 1.89 and 2.74. tarkistus-2 gives ΔE = 0.967 eV and λ = 1282 nm, mistakes 2279 and 821 nm. Exit ticket 12.09 eV, plus the ≤3.40 / >10 / <1.51 eV bounds. Recall item 1.89/3.02 eV. Visible band 1.77–3.26 eV.
- Sim absorption logic, recomputed with TOL 0.03 eV, levels to n = 30, from n = 1: 10.20 eV → n = 2, 11.00 eV passes, 12.10 eV → n = 3, 14.00 eV ionises with E_k = 0.40 eV. Every slider value from 13.20 to 13.55 eV is absorbed, as the model box says. No pair of levels differs by 11.0 eV.
- Sim code: En, lamNm, the ionisation test hf ≥ −E_l and E_k = hf + E_l implement the lesson's model. Lyman, Balmer and Paschen lines all fall inside their strip zones. The model box states the limits: given levels, schematic radii, the shortened 1–2 gap, the tolerance, and an atom always in state n_l.
- Experiments: koe-1, koe-2 and koe-3 lock mode and n_l and vary only n_u or hf. Their initial values are valid, the slider step 0.05 eV reaches every value they ask for, and simState carries dE, lambda, nEnd and Ek.
- Predictions 1–3, recall, find-the-error and tarkistus-1: exactly one correct option each, and every distractor's feedback names the right physics.
- Figures. Level diagram: 68 px/eV for n ≥ 2, to scale as claimed. Spectrum: 1.23 px/nm, lines at 410/434/486/656 nm and the limit at 365 nm placed correctly. The absorption figure's levels are to scale. The Bohr radii are about 1:4:9.
- Physics content: the energy zero, the negative bound energy, ionisation with the excess energy as kinetic energy, and absorption only at level differences. The Bohr model's postulates, r₁ = 0.053 nm and r ∝ n², and its limits (single-electron atoms only, line intensities, no real orbit) are right and consistent across theory, summary, model answers and exit ticket. The scope stays within FY8: E_n is given as data and is not derived.
