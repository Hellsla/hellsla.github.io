VERDICT: PASS
CONTENT-HASH: 921c6798cb389653

## Blocking

## Polish
- inquiry.json johtopaatos model — "alpha takes the nucleus two cells down and to the left" can be misread. The shifts figure says Z − 2, N − 2 — write "two cells down and two to the left".
- figure fy8-8/spectrum — the step near 1050 keV is a Compton-edge shape. The text calls it "a gentle detector background", which is level C. Optional: "(Compton scattering in the detector)".
- lesson-answers.py "kert" (the hydrogen 3 → 2 photon) is stale now that kertaus asks for ionisation.

## Checked
- Sim code (changed): CHAIN is the U-238 main branch, with Pa-234m. My script finds 8 α and 6 β⁻, each step obeying α (Z − 2, A − 4) or β⁻ (Z + 1, A unchanged). N runs 146 … 124. The green cells (Tl-203/205, Pb-204/206/207/208, Bi-209) are the only stable nuclides in the window. At 1280 px the cells and ticks sit at the correct N and Z. simState gives k, Z, N, A and mode, and k is the only parameter. The sim box states the limits: main branch only, schematic nucleus, no timing.
- Worked example, recomputed: E = 1,0600·10⁻¹³ J and λ = 1,8740 pm. 500 nm is 2,67·10⁵ times longer. Ba-137 is right, and the solution is symbolic first.
- tarkistus-2: λ = 8,8256 pm. The keV-as-eV mistake gives 8826 pm. Ratio 4,71.
- Co-60: 1173,2 + 1332,5 = 2505,7 keV. The ENSDF gap is 0,033 keV and the recoil I compute is 0,028 keV, so "about 0,03 keV, mostly rounding" is right. The interpret tolerance accepts 2505,8.
- Levels figure "to scale": the measured ratio 82/154 = 0,532 matches 1332,5/2505,8. The spectrum peaks sit at the correct energies on the axis.
- siirto: 28/4 = 7 α and 4 β⁻. The mistakes 28, 10 and 5 have correct feedback.
- Predictions 1–2, kertaus, virhe and tarkistus-1: exactly one correct option each, and every distractor's feedback gives the right reason.
- Chart-of-nuclides figure: N = Z runs at 45° in data units, the band ends near N ≈ 126, Z ≈ 83, β⁻ is below the band and β⁺ above it, and the α arrow points down-left.
- Electron capture, the β± equations, the eV/keV scale, the sizes of nucleus and atom, and the exit ticket (Po-210 → Pb-206; C-14 has 6 p and 8 n) are correct.
- The content hash was 921c6798cb389653 at the start and at the end.
