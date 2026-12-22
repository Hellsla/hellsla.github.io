VERDICT: PASS
CONTENT-HASH: e3d8f55c5606cd4e

## Blocking

## Polish
- lesson.md "The photon: a quantum of light energy" — "If $hf > W$, the electron is released" while the formula section and summary say $hf \geq W$ — write "If $hf \geq W$" so the boundary case is stated once, the same way everywhere.
- lesson.md "The photoelectric equation" — the reason $E_\text{k,max}$ is a maximum names only energy lost on the way to the surface; electrons more tightly bound than the most weakly bound one (the lower line in figure "energia") also need more than $W$ — consider adding "or was bound more tightly" (C-level, optional).
- inquiry.json siirto solution, Reasonableness — "detects the visible light up to the beginning of the red end" while $653\,\text{nm}$ is already inside red (from about $620\,\text{nm}$) — say "detects orange and the shorter-wavelength part of red, but not deep red such as $700\,\text{nm}$".

## Checked
- One Python recomputation of every number in lesson.md, inquiry.json and exit-ticket.json with my own formulas: wave-model time $6.9 \cdot 10^3\,\text{s}$, $hc = 1240\,\text{eV nm}$, 500 nm $3.97 \cdot 10^{-19}\,\text{J}$ = 2.48 eV, $\lambda_0$ Na 543.9 nm, Zn 287.7 nm, 365/254 nm vs zinc, worked example 0.782 eV (symbolic first, conversions right), pysähdy ratio 5.3, retrieval frequencies, koe-3 values (500/400 nm: 2.48/3.10 eV, 0.20/0.82 eV; 540 nm 0.016 eV, 545 nm none), siirto 652.6 nm and both mistake values, tarkistus-2 2.756 eV and its mistake, exit 6.6e-19 J ≈ 4.1 eV, 2.10/2.64 eV. All agree.
- Figure "kuvaaja" (said to be to scale): pixel positions give $f_0$ 5.51 and 10.42 ·10¹⁴ Hz, Na end 4.34 eV, Zn end 2.31 eV, lines parallel, slope triangle 4.0·10¹⁴ Hz × 1.656 eV = $h$ in eV s, on the sodium line.
- Figure "energia": 1.91 / 2.28 / 3.06 eV and 0.78 eV correct; "ilmio" 650 vs 254 nm on zinc consistent with the text.
- sim.js physics: $E = hc/\lambda$, emits iff $E \geq W$, $E_\text{k,max} = E - W$, $n = 0.4 I$ only when emitting; energy panel to scale (0–7 eV covers 200 nm, 6.2 eV); readouts at load match (screenshot 1280 px: 7.40·10¹⁴ Hz, 3.06 eV, 0.78 eV, 20/s). The changed code (bar sheen, picture) touches no physics.
- simState gives `E`, `Ek`, `n` at each experiment's initial values; each experiment locks wavelength+metal or intensity+metal and varies one parameter; "intensity = photon rate" is stated in the model box and koe-3.
- Model box states the limits (quantum efficiency, electron counts, surface-dependent W, photon rate vs power).
- Predictions: exactly one correct option each; every distractor's feedback gives the right mechanism and model numbers (8→16 /s, 0.78 eV).
- tarkistus-1, virhe, kertaus: one correct option each, feedback correct.
- Causality: one photon to one electron, intensity = number of photons for one colour; wave-model contrasts stated correctly; scope inside FY8 (E = hf, eV by substitution).
- Hash at start and end: e3d8f55c5606cd4e.
