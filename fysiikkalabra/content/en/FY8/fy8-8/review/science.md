VERDICT: PASS
CONTENT-HASH: 8acc38b619a83b3b

## Blocking

## Polish
- lesson.md:230 — "typically tens of kiloelectronvolts or more" sits next to the summary's "tens or hundreds of kiloelectronvolts or megaelectronvolts" (line 376). Both true; use the summary's wording in both places.
- lesson.md:206 — "from the innermost electron shell" is a fair simplification (C), since the K shell is the most likely one. "Usually from the innermost shell" would also allow L-shell capture.

## Checked
- U-238 series in sim.js `CHAIN` and lesson-answers.py: every step follows alpha (Z-2, A-4) or beta minus (Z+1, A unchanged). 8 alpha and 6 beta decays to Pb-206, the NNDC main branch. Experiment 1 sets `k` = 0 and varies `k`. `simState` gives Z, N, A and mode at every step.
- Recomputed in one script: Worked example: λ = 1.874 pm, and 500 nm / λ ≈ 2.67·10⁵. tarkistus-2: 8.826 pm, the eV mistake gives 8826 pm, and the energy ratio is 4.71. Interpret: 2505.7 keV, with mistakes at 1332.5 and 159.3 keV. siirto: 7 alpha and 4 beta. kertaus: 13.6 eV, and 10.2 eV for n = 2. Exit ticket: Pb-206 and 8 neutrons. All agree with lesson-answers.py.
- Co-60 → Ni-60: the levels 2505.8 and 1332.5 keV and the gamma lines 1173.2 and 1332.5 keV match ENSDF. My own recoil estimate, E²/(2Mc²), is 0.028 keV, against a gap of 0.033 keV, so the claim "about 0.03 keV, the rest rounding" holds.
- The levels figure is to scale, as its label says (0.108 px/keV for both levels). The spectrum figure has its peaks at 1173.2 and 1332.5 keV and calls its shape schematic.
- Shifts figure: α goes to (N-2, Z-2), β⁻ to (N-1, Z+1), β⁺ to (N+1, Z-1), and γ stays in place. On the chart of nuclides, the β⁻ region is below the band and β⁺ above it, and the alpha arrow points diagonally down and left.
- Decay equations, electron capture, the misconception and the continuous beta spectrum: correct and in scope.
- Every prediction, kertaus, virhe and tarkistus-1 has exactly one correct option. Distractor feedback names the right error.
- The model answers of johtopaatos and tarkistus-3 and the exit ticket agree with the theory.
- Hook and reflection: Am-241 → Np-237 by alpha decay with a gamma photon; tens of thousands of decays per second is plausible.
- The worked example solves the unknowns symbolically before substituting (A' = A, Z' = Z + 1, λ = hc/E). Four figures, from 661.7 keV.
