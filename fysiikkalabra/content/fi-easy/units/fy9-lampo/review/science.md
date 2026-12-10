VERDICT: PASS
CONTENT-HASH: 5431da39d02e4faf

This is a delta review of the new tasks fy9-lampo-s9 and fy9-lampo-s10 only (fi-easy); the rest of the unit was not judged. It is the second round, after the fixes to the first round's Blocking items. Since then only the s9 d `calculation` rubric detail was shortened to `ρV = 376 g; 484 g − 376 g ≈ 108 g`; it is still correct.

## Blocking
(none)

## Polish
- s9 d, Yleisiä virheitä: could add $(p_\text{v}-p_\text{k}(10\,{}^\circ\text{C}))\,VM/(RT_{10}) \approx 126\,\text{g}$. This forgets that the vapour pressure itself falls as the closed room cools.
- s9 c, Hyväksytään myös: this uses $17{,}29\,\text{g/m}^3$, which the task text does not give. MAFY allows it, so this is fine.

## Checked
- Fixes since the first round: s10 a tolerance is 0,02, so the error 101 kPa (2,4 % off) is no longer accepted as correct. s10 b and c have `check: false` and are marked by the rubric only, so the named error 104,4 kPa can no longer pass a field. The s9 d model answer now states the assumptions the rubric's `assumptions` point asks for, and the criterion matches it. The s10 b hint uses $p_\text{ilma}/T$. The s10 d model answer now says "neljä kertaa niin paljon kuin ilman osapaine", consistent with the ×43 growth stated after it.
- Recomputed independently: s9 $p_\text{v}=1{,}637$ kPa; ratio 1,33; $n=26{,}88$ mol; $m=483{,}9$ g (density route 484,1 g); $\rho V=376{,}4$ g; condensed water 107,5–108,4 g by all three routes. s10: 98,66 kPa; 102,03 + 4,246 = 106,27 kPa; 125,59 + 101,325 = 226,9 kPa; Δp_air 26,9 and Δp_vap 99,0 kPa (79 %); ×43 vs ×1,27; 0,59 g of vapour at 100 °C.
- MAFY values are used at the right temperatures. "Dew point between 10 and 20 °C" holds because vapour pressure rises steadily with temperature (≈ 14,4 °C).
- Model: rigid vessel, liquid remains, constant amount of air, saturated vapour, Dalton. These are consistent, and the mechanism in d is right.
- Marking: points 15 + 15, every criterion earned by the model answer, alternative methods accepted. Units and significant figures are fine. The remaining fields (s9 a 3 %, s9 c 4 %, s10 a 2 %) reject the listed errors.
- Tasks are original.
- fi-easy: the short-sentence rewrite keeps every number, formula and causal step of fi. The new hint "osapaine on yhden kaasun osuus kokonaispaineesta" is a fair simplification at this level (C).
