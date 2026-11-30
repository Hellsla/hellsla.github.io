VERDICT: FAIL
CONTENT-HASH: ea08d1c09b89b8e6

## Blocking
- lesson.md:278 — A (causality, internal consistency): the summary says the gamma energy "on tyypillisesti kymmeniä tai satoja kiloelektronivoltteja tai megaelektronivoltteja, joten gammaspektri on viivaspektri". This makes the size of the energy the reason for the line spectrum. The cause is the quantised levels, and the theory at line 130 says so correctly ("Siksi ytimen gammaspektri on viivaspektri" after the quantised levels). — Fix: put the cause on the quantisation, e.g. "Ytimen energia on kvantittunut, joten gammaspektri on viivaspektri. Gammafotonin energia on tasojen erotus $E_\gamma = E_\text{y} - E_\text{a}$, tyypillisesti kymmeniä tai satoja kiloelektronivoltteja tai megaelektronivoltteja."

## Polish
- inquiry.json:184 — the text says "Kuvassa on gammailmaisimella mitatun spektrin muoto", but source_note says the shape is drawn schematically. Write "kaavamainen kuva mitatusta spektristä" so the two agree. The figure's continuum below the peaks is a good touch.
- inquiry.json:294 — "Sarjassa on siis oltava $4$ beeta miinus -hajoamista, ja kumpikin kasvattaa…": "kumpikin" means one of two. Use "jokainen".
- lesson.md:108 — the formula is named "elektroninsieppaus" but the text calls it "elektronisieppaus". Use one term, the MAFY form if MAFY has one.

## Checked
- Recomputed everything in one script. Cs-137: $E = 1{,}0600\cdot10^{-13}$ J, $\lambda = 1{,}874$ pm, and 500 nm / λ ≈ 2,67·10⁵. Tc-99m: 8,826 pm, and the eV mistake gives 8826 pm. Ratio 4,71 both ways. Co-60: sum 2505,7 keV and the mistake 159,3 keV. Recoil: 0,028 keV from E²/2Mc² against the ENSDF difference of 0,033 keV. H atom: 13,6 eV and 10,2 eV. lesson-answers.py agrees.
- The U-238 main branch matches NNDC step by step: U→Th→Pa(m)→U-234→Th-230→Ra→Rn→Po-218→Pb-214→Bi-214→Po-214→Pb-210→Bi-210→Po-210→Pb-206, with 8 α and 6 β⁻. The STABLE cells (Tl-203/205, Pb-204/206/207/208, Bi-209) are right and match the 1280 px capture. U-235→Pb-207 gives 7 α and 4 β⁻, and every listed mistake is outside the tolerance.
- Sim: the arrows go α (−2,−2) and β⁻ (N−1, Z+1). simState has k, Z, N and A, which koe-1 measures. k is the only parameter, so the setup isolates it. The model box states the branching, the Pa-234m isomer, the schematic nucleus and that the sim shows no timing.
- Figures: the nuclide-chart band and the N = Z line fit their axes (Pb-208 region at N≈126, Z≈82). Shifts figure: the cell offsets are right for α, β⁻ and β⁺. The levels figure really is to scale (80:70 px against 1332,5:1173,2).
- Options: the predictions, kertaus, virhe and tarkistus-1 each have exactly one correct option, and every distractor's feedback is right. The explain model answers and the exit ticket agree with the theory.
- Decay equations, electron capture (Be-7→Li-7, Z−1, possible below the β⁺ threshold), the continuous β spectrum and the discrete α energies are correct. Everything is inside FY8's central contents.
- Hook: about 37 kBq gives "kymmeniätuhansia α/s", which is plausible. Am-241→Np-237 is shown by the sim's range Z ≤ 93.
