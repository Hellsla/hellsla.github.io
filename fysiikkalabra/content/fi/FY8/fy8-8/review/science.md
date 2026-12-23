VERDICT: PASS
CONTENT-HASH: 9fbee3a784b443dd

## Blocking

## Polish
- lesson.md, Yleinen virhekäsitys and Tiivistelmä — these say "elektronisieppauksessa", but the theory and the formula label say "elektroninsieppaus". Use one form throughout (carried over).
- inquiry.json siirto solution, Järkevyys — "jotka kumpikin kasvattavat" refers to four decays. Write "kukin" (carried over).
- lesson-answers.py — `kert` (hydrogen 3 → 2, 1,889 eV) belongs to no current item. Delete it (carried over).

## Checked
- Sim code (changed): CHAIN is the NNDC main branch U-238 → Pb-206. My script checks each step against its mode (α: ΔZ −2, ΔA −4; β⁻: ΔZ +1, ΔA 0) and counts 8 α and 6 β⁻. STABLE matches Tl-203, Pb-204, Tl-205, Pb-206, Pb-207, Pb-208 and Bi-209 as [Z, N], and the 1280 px capture draws those cells where they belong. simState holds k, Z, N, A and mode, which are koe-1's measured keys. The model box states its limits: main branch only (Bi-214 has a small α branch), Pa-234m, Bi-209 practically stable, a schematic nucleus, and no timing.
- Worked example: E = 1,0600·10⁻¹³ J, hc = 1,9865·10⁻²⁵ J m, λ = 1,8740 pm, and 500 nm / λ ≈ 2,67·10⁵. Correct.
- tarkistus-2: 8,8256 pm; the eV-for-keV mistake gives 8826 pm; the ratio 661,7 / 140,5 = 4,71. Correct.
- Co-60: 1173,2 + 1332,5 = 2505,7 keV. I computed the recoil from E²/(2Mc²) as about 0,028 keV, so the "≈ 0,03 keV, rest rounding" explanation is right. The relative tolerance 0,005 accepts 2505,8.
- The levels figure is to scale as it claims: the 72 px and 83 px spacings have the ratio 0,87, against 1173,2 / 1332,5 = 0,88. The spectrum figure has its peaks at the labelled energies and is called schematic.
- Nuclide chart figure (N = Z line, band, β⁻ below, β⁺ above, α down-left) is right; the shifts figure's α, β⁻ and β⁺ moves are exact on its grid.
- siirto: U-235 → Pb-207 gives 7 α and 4 β⁻. The mistake values and feedback are right.
- Exactly one option is correct in each of kertaus, ennuste-1, ennuste-2, virhe and tarkistus-1, and every distractor's feedback names the actual error.
- The theory is correct: electron capture with the Be-7 example and the energy argument against β⁺, the continuous β spectrum explained by ν̄, Cs-137 feeding mainly Ba-137m, Tc-99m 140,5 keV, the Am-241 activity and the size ratio. The exit ticket is right.
- The content hash was 9fbee3a784b443dd at the start and at the end.
