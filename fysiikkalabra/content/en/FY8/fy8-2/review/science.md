VERDICT: PASS
CONTENT-HASH: 26a0b3da838c28a6

## Blocking

## Polish
- lesson.md:108, inquiry.json:347 (siirto solution) — "gives away part of its energy in small steps as heat to the vibrations of the molecule" treats vibrational (internal) energy as heat; the summary (lesson.md:252) already says it correctly — write "turns part of its energy into vibrational internal energy, which is transferred as heat to the surroundings", in line with the guardrail.
- inquiry.json:120 (sim `model`) — "they are measured values" is said of a formula $E_n = -13.6\,\text{eV}/n^2$; "the levels agree with values measured from the spectrum and are given here as data" would match the scope note better.

## Checked
- One Python script recomputed every number: H table (−1.51, −0.85, −0.54, −0.38 eV), Balmer 656/486/434/410/397 nm, gaps 170/52/24 nm, Lyman 122–94 nm, try-it items (653/500/365 nm → 1.90/2.48/3.40 eV vs differences 1.9/3.4 eV), worked example 3.1039e-19 J → 1.9375 eV, kertaus 1.91/3.02 eV, virhe 1.05e-25 "m" and 656 nm, siirto 0.7221 eV (mistakes 9.92, 3.06, 2.34, −0.722), check 2 2.2711 eV (mistakes 3.64, 0.440), CO₂ 0.083/0.29/0.46 eV. All agree with the text and lesson-answers.py.
- Worked example: symbolic first, conversions shown, three sig figs justified by 640 nm, and the reasonableness check really checks the result (visible range, compared with 656 nm).
- Figures: the spectra figure's scale is 1 px/nm, and its lines sit at 410/434/486/656 nm as it says. The level diagram (22 px/eV) and the fluorescence diagram (3.40 : 2.38) are to scale. The lamp spectrum matches the Hg lines from NIST. The option graphs have the right shapes (gap ratios 170:52:24).
- Model conditions are stated where they are used: the exact-match condition with line width and ionisation exception, cold gas absorbing only from the ground state, visible Balmer absorption only in hot gas (Sun), unequal transition strengths.
- Predictions: exactly one correct option in each. Each distractor's feedback names the right mechanism.
- Interpret task: mercury is the only consistent answer, and the distractor feedback is right (656, 588, 589 nm missing).
- Experiments: koe-1 locks mode and n_l=2 and varies n_u; koe-2 locks absorption and n_l=1. The `simState` keys dE and lam exist, and the koe-2 setup capture shows a valid state (10.20 eV, 122 nm).
- sim.js uses the lesson's constants, ΔE = E_u − E_l and λ = hc/ΔE, and the UV/vis/IR limits 380/750 nm. n_u ≤ n_l is disabled. Lines beyond 900 nm are shown as an edge arrow, as the calc box says. Brightness is not modelled, and the model box says so.
- Exit ticket (three lines of 1, 2 and 3 eV; anti-Stokes excluded with its condition stated) and the explain model answers agree with the theory.
- Scope: E = hf, the H levels as given data, no Schrödinger equation. The greenhouse box is optional, as the slot says.
