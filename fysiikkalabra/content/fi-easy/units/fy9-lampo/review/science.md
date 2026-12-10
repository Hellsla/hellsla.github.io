VERDICT: FAIL
CONTENT-HASH: 0f1889a5b287c20b

This is a delta review of the new tasks fy9-lampo-s9 and fy9-lampo-s10 only (fi-easy); the rest of the unit was not judged.

## Blocking
1. **s10 a and b, answer fields accept the named common errors (A, assessment).** The relative tolerance is at least 2 %, and these parts allow 3 %. In a), the listed error "air pressure = the whole 101 kPa" is 2,4 % from 98,66 and is marked correct. In b), the listed error "101 kPa · 303,15/293,15 = 104,4 kPa" is 1,7 % from 106,3. The 2 % floor (`virhe.js` flJudge) accepts it whatever the tolerance, and that error is the point of the part. Fix: in a), `"tolerance": 0.02`, so 101 shows as "Lähellä" and not "oikein". In b), add `"check": false` (no field), or change the data so the error falls outside 2 %.
2. **s9 d, the rubric's `assumptions` point is not earned by the model answer (A, rubric vs. solution).** The solution never states its assumptions. Add one sentence to d's Periaate or Järkevyys (in this language too): the room is sealed (given), the vapour reaches equilibrium and is saturated at $10\,{}^\circ\text{C}$, the temperature is the same throughout the room, and the surfaces absorb no moisture.
3. **s10 d model answer: "Vesihöyryn paine kasvaa … ≈ 99 kPa, eli noin nelinkertaisesti" (A, quantitative/consistency).** "Kasvaa nelinkertaisesti" says the vapour pressure quadruples. In fact it grows about 43-fold, as the next paragraph and Hyväksytään myös say. The intended meaning is that the increase is about 3,7 × that of the air. Change it to "eli noin neljä kertaa niin paljon kuin ilman osapaine". (The en text, "about four times as much", is correct.)

## Polish
- s10 b, hint 2: "joten $p/T$ on vakio" should be $p_\text{ilma}/T$. A bare $p$ invites the very error of item 1.
- s9 d, `assumptions` criterion: "all excess vapour condenses" follows from saturation and is not an assumption. The real assumptions are equilibrium and no absorption by surfaces.
- s9 d, Yleisiä virheitä: add $(p_\text{v}-p_\text{k,10})VM/(RT_{10}) \approx 126\,\text{g}$. This forgets that the vapour pressure itself falls on cooling.
- s10 c: the unlisted error "$101\,\text{kPa}\cdot T'/T + p_\text{k}'$" gives 229,9 kPa, which is 1,3 % off and accepted.
- s9 c, Hyväksytään myös: this uses 17,29 g/m³, which the task text does not give (MAFY allows it; fine).
- fi-easy solutions.md is identical to fi (formulas kept).

## Checked
- Recomputed independently: s9 $p_\text{v}=1{,}637$ kPa; ratio 1,33; $n=26{,}88$ mol; $m=483{,}9$ g (density route 484,1 g); $\rho V=376{,}4$ g; condensed 107,5 g (107,7 g by density, 108,4 g by ideal gas at 10 °C); ideal-gas check 375,5 g. s10: 98,661 kPa; 102,03 + 4,246 = 106,27 kPa; 125,59 + 101,325 = 226,91 kPa; Δp_air 26,9, Δp_vap 99,0 kPa, 79 % of the rise, ×43 vs ×1,27; vapour at 100 °C 0,033 mol ≈ 0,59 g; overpressure 125,6 kPa. All agree with the solutions and answers.py.
- MAFY values used at the right temperatures. The dew point lies between 10 and 20 °C by monotonicity (Magnus gives ≈ 14,4 °C), so the claim is justified.
- Model: rigid vessel, constant air amount, liquid remains, saturated vapour, Dalton. These are consistent, and so is the mechanism in d (more molecules leave the liquid). Points add up (15 + 15). Other criteria are earned by the model answers. The s9 d tolerance is fair (the 2 % floor; rounding m to 480 g gives 104 g, inside 5 %; the part has no field). Units and figures are fine.
- Tasks are original (invented situations, no YTL text).
