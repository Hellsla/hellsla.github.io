VERDICT: PASS
CONTENT-HASH: 5917c15ffaa7284e

## Blocking

## Polish
- lesson.md:150 — "Jos $hf > W$, elektroni irtoaa" sounds as if every energetic photon frees an electron, but the sim's Mallin oletukset says only a small share do. Fine at this level (C); "voi irrota" would match the model box.
- assets/sims/fy8/fy8-1/sim.js:1024 — speed `40 + 150·√ek` px/s keeps electrons visibly fast when $E_\text{k,max} \approx 0$ (540 nm, Na). A smaller offset would show "nearly zero kinetic energy" better.
- lesson.md:371 — "intensiteetti määrää irtoavien elektronien määrän" holds for one colour with $hf \geq W$. Line 176 states the condition (C); the summary could repeat it.

## Checked
- One script recomputed every number from the task data with my own formulas and compared it with lesson-answers.py: eV conversions, 500 nm (3,97·10⁻¹⁹ J, 2,48 eV), 1240 eV·nm, λ₀ Na 543,9 / Zn 287,7 nm, f₀, worked example 0,782 eV, siirto 652,6 nm and its mistakes, tarkistus-2 2,756 eV, exit ticket, retrieval, wave-model time 6,9·10³ s ≈ 1,9 h. All agree.
- Figure "kuvaaja" (to scale): Na f₀ px 207,6, Zn px 307,0, endpoints 4,34 / 2,31 eV; the slope triangle lies on the Na line and gives 4,14·10⁻¹⁵ eV·s = h. Figure "energia": 1,91 / 2,28 / 3,06 eV and 0,78 eV are to scale.
- Worked example: symbolic first, conversions shown, rounding justified, a real check.
- The four wave-model failures are stated correctly. "One photon, one electron" carries its condition ("tavallisessa valossa"). The reason for "suurin" is a fair simplification (C).
- Sim: emission iff hc/λ ≥ W, E_k,max = E − W, n = 0,4·I. This matches sim-spec, the calc box and lesson-answers. The energy panel is to scale. The model box states its limits (intensity = photon rate, low yield, surface-dependent W).
- Experiments: each locks the right parameters and varies one; simState gives E, Ek and n. The 5 nm step reaches 540/545 nm, as the koe-3 solution uses.
- Predictions, virhe, tarkistus-1: exactly one correct option each, and every distractor's feedback gives the right physics and numbers.
- The johtopäätös and tarkistus-3 model answers agree with the theory.
- Scope: within FY8's täsmennys; no de Broglie, no stopping voltage.
- Work functions Na 2,28, Mg 3,68, Zn 4,31 eV are typical. The UV-C safety note is present.
