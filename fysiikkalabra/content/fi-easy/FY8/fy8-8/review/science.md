VERDICT: PASS
CONTENT-HASH: 4297972e4cafbcda

## Blocking

## Polish
- lesson.md:373, 378: Yleinen virhekäsitys and Tiivistelmä say "elektronisieppaus(-ssa)", but the theory and the formula label (lines 208–210) say "elektroninsieppaus". Use one form. (Carried over.)
- inquiry.json siirto, solution, Järkevyys: "$4$ beeta miinus -hajoamista, ja kumpikin kasvattaa…". "Kumpikin" means one of two. Use "jokainen". (Carried over.)
- lessons/FY8/fy8-8/lesson-answers.py: `a["kert"]` (the H 3→2 photon, 1,889 eV) belongs to an old version of the kertaus item and nothing uses it now. The `tark2` comment says 8,825 pm, but the value is 8,8256, which rounds to 8,826. Fix both.
- lesson.md:180 (chart): the band's tip reaches Z ≈ 85, but the last stable nuclides are Z 82–83. Acceptable in a schematic figure; ending it at Z ≈ 83 would match the alt text.

## Checked
- Sim CHAIN: compared with NNDC's main branch. U-238 → … → Pb-206 obeys α (ΔZ −2, ΔA −4) and β⁻ (ΔZ +1, ΔA 0) at every step: 8 α and 6 β⁻. STABLE holds exactly Tl-203, Pb-204, Tl-205, Pb-206, Pb-207, Pb-208 and Bi-209 (seen in the 1280 px shot).
- Model box: the side branches, Pa-234m, Bi-209 "practically stable" and "no time scale" are correct and state the limits.
- koe-1: the one parameter is k, and simState gives Z, N, A and mode. The value labels 1/2/0 match the code.
- Recomputed in one script: Cs-137 λ = 1,8740 pm, E = 1,0600·10⁻¹³ J, the 500 nm ratio 2,67·10⁵; Tc-99m λ = 8,8256 pm and the keV-as-eV mistake 8826 pm; the ratio 4,71; Co-60 sum 2505,7 keV and the mistake 159,3; the U-235 series gives 7 α and 4 β⁻; 13,6 eV and 10,2 eV; the exit ticket gives Pb-206, and C-14 has N = 8. All agree.
- Co-60: levels 2505,8 and 1332,5 keV and gammas 1173,2 and 1332,5 keV are the ENSDF values. My recoil is ΣE²/2Mc² ≈ 0,028 keV, so "noin 0,03 keV" holds. The levels figure, said to be to scale, is: the gap ratio is 0,108/0,108.
- Electron capture: the general equation and the Be-7 → Li-7 example are right. "Possible when positron emission lacks energy" is correct.
- Shifts figure: α moves (−2, −2), β⁻ (N −1, Z +1) and β⁺ (N +1, Z −1). This matches the conclusion's "ylös ja vasemmalle".
- Predictions, Etsi virhe and the checks: exactly one option is correct in each, and every distractor's feedback names the right physics.
- Scales: nucleus/atom "kymmeniätuhansia" and the hook's α rate (about 37 kBq of Am-241) are right.
- The content hash was 4297972e4cafbcda at the start and at the end.
