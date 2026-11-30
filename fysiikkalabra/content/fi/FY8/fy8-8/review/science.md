VERDICT: PASS
CONTENT-HASH: 8b072e1e47e3d6e1

## Blocking

## Polish
- lesson.md:220 — the formula label says "elektroninsieppaus", but the text (l. 218) and the summary say "elektronisieppaus" — use one form (check the MAFY name in kaavanimet.tsv).
- inquiry.json siirto solution, Järkevyys — "4 beeta miinus -hajoamista, jotka kumpikin kasvattavat" — "kumpikin" means two; write "kukin".
- lesson-answers.py:803-804 — `kert` (hydrogen 3 → 2, 1,889 eV) belongs to a retrieval item that no longer exists; delete it so the file holds only numbers the lesson uses.
- lesson.md:218 — "sisimmältä elektronikuorelta" is the usual case (K capture), not the only one; "yleensä sisimmältä" would be exact (C level, optional).

## Checked
- Recomputed in one script: Cs-137 example E = 1,0600·10⁻¹³ J, hc = 1,9865·10⁻²⁵ J m, λ = 1,874 pm, 500 nm / λ ≈ 2,7·10⁵; Tc-99m λ = 8,826 pm (keV-as-eV mistake 8826 pm), ratio 4,71; Co-60 sum 2505,7 keV, mistakes 1332,5 and 159,3; U-235 → Pb-207: 7 α, 4 β⁻; ionisation 13,6 eV, n = 2 10,2 eV. All agree with lesson-answers.py and the texts.
- Co-60 recoil from E²/(2Mc²): 0,028 keV ≈ 0,03 keV as stated; rounding explains the rest of the 0,1 keV gap.
- U-238 main branch (sim CHAIN and lesson-answers): every step obeys α (Z−2, A−4) / β⁻ (Z+1, A); 8 α + 6 β⁻ to Pb-206; Pa-234m and Bi-214 branching stated in the model box.
- Sim: state from data, not a computed formula (the model box says so); simState gives k, Z, N, A, mode for koe-1 (initial k = 0, nothing to lock); stable cells Tl-203/205, Pb-204…208, Bi-209 correct; alpha drawn 2p + 2n, β⁻ as e⁻ + ν̄.
- Figures: levels diagram to scale (1332,5 / 2505,8 = 0,53 in the drawn spacing); spectrum peaks at the right energies, shape declared schematic; nuclide chart band near N = Z for light nuclei, ending near Z = 82, N = 126, β⁻/β⁺ regions on the right sides, α arrow down-left; shifts figure moves α (−2, −2), β⁻ (+1 Z, −1 N), β⁺ (−1 Z, +1 N).
- Decay equations, positron/electron notation, electron capture and gamma equations conserve A and charge; definitions match the glossary.
- Predictions, Etsi virhe and Käsitetehtävä: exactly one correct option each; each distractor's feedback names the real error.
- Worked example: symbolic first, conversions shown, four significant figures justified by 661,7 keV, a real reasonableness check.
- Scope: within the FY8 contents "atomiytimen rakenne ja muutokset, radioaktiivinen hajoaminen"; no decay law or binding energy used early.
- Exit ticket (Po-210 → Pb-206; C-14: 6 p, 8 n) and tarkistus-3's model answer agree with the theory.
