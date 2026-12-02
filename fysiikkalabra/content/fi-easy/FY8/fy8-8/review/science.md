VERDICT: PASS
CONTENT-HASH: 8809b63ca9adf858

## Blocking

## Polish
- inquiry.json (gammaspektri, text) — it says "Kuvassa on gammailmaisimella mitatun spektrin muoto", but source_note says the peak shape is drawn schematically — write "kaavamainen kuva mitatusta spektristä" so the two agree (carried over from round 1).
- inquiry.json (siirto, solution, Järkevyys) — "$4$ beeta miinus -hajoamista, ja kumpikin kasvattaa…": "kumpikin" means one of two — use "jokainen" (carried over from round 1).
- lesson.md:208 — the formula is named "elektroninsieppaus" but the text calls it "elektronisieppaus" — use one form, MAFY's if MAFY has one (carried over from round 1).

## Checked
- The round-1 blocking item is fixed. Tiivistelmä (lesson.md:378) now names the quantised nuclear energy as the cause of the line spectrum. The typical energy range is now a separate fact, and it agrees with the theory at line 230 and with the glossary's gammasäteily entry.
- I recomputed everything in one script. Cs-137: $E = 1{,}0600\cdot10^{-13}$ J, $\lambda = 1{,}874$ pm, and 500 nm/λ ≈ 2,67·10⁵. Tc-99m: 8,826 pm; the eV mistake gives 8826 pm. The ratio is 4,71 both ways. Co-60: the sum is 2505,7 keV; the mistake gives 159,3 keV. The recoil from E²/2Mc² is 0,016 + 0,012 ≈ 0,03 keV. H atom: 13,6 eV and 10,2 eV. U-235→Pb-207: 7 α and 4 β⁻. Size ratio: 10⁴–10⁵. lesson-answers.py agrees with all of these.
- Sim (the code change that made this a full review): the CHAIN is the NNDC main branch U-238→…→Pb-206 with 8 α and 6 β⁻. Every step obeys α (Z−2, A−4) and β⁻ (Z+1, A unchanged). The STABLE cells are right (Tl-203/205, Pb-204/206/207/208, Bi-209). The arrows go from (N, Z) to (N, Z) in the colour of the decay. simState gives k, Z, N and A, the values koe-1 measures. k is the only parameter, so nothing else needs locking. The model box states the branching, Pa-234m, that the nucleus picture is schematic and that the sim shows no timing.
- The values mapping (1 alfa, 2 beeta miinus, 0 pysyvä) matches the mode codes in sim.js.
- Figures: the nuclide-chart band and the N = Z line fit their axes. In the shifts figure the offsets for α, β⁻ and β⁺ are right. The levels figure, which says it is to scale, is to scale.
- Options: each of the predictions, kertaus, virhe and tarkistus-1 has exactly one correct option, and the physics in every distractor's feedback is right.
- The explain model answers and the exit ticket (Po-210→Pb-206; C-14: 6 p and 8 n) agree with the theory.
- The decay equations, electron capture (Be-7→Li-7, possible below the β⁺ threshold), the continuous β spectrum and the discrete α energies are correct.
- Everything stays inside FY8's central contents and the slot's täsmennys (gamma spectrum as evidence of the nuclear energy levels).
