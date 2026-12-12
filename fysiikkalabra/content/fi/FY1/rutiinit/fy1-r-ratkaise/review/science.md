VERDICT: PASS
CONTENT-HASH: 20ab545702aac615

## Blocking
None.

## Polish
- Still open from round 1: liquid densities go up to 1,99 g/cm³. Such liquids exist, but common ones stop at about 1,8 g/cm³ (sulfuric acid). A top value of `1.85` would be closer to real liquids.

## Checked
Round 2 (delta). This report replaces the round-1 report (FAIL, hash 44099b192e964299).
- **Metal density (round-1 Blocking 1): fixed.** The `kappale` lower bound is now 2.70 g/cm³ (aluminium) in both `tilavuus` and `massa`. In the regenerated table, no metal row has ρ < 2,70 g/cm³: the minimum is 2,70 and the maximum 9,99. The answers stay realistic: metal volumes run from 1,04 to 185 cm³ and metal masses from 27,0 to 998 g, all under 1000.
- **Replaced hand tests**, worked out by hand: 100 g / 4,00 g/cm³ = 25,0 cm³ and 4,00 g/cm³ · 50,0 cm³ = 200 g. Both agree. All 20 hand tests agree when recomputed.
- **The whole table recomputed again.** I re-ran my script (`/tmp/claude-0/s/677450854640/scratchpad/sci/rk.py`) on all 1 200 regenerated rows. Every answer and every sn agrees with my own formulas. Three error values differed at first: `tilavuus#0179` 26,9·3,50 = 94,150, `tilavuus#0271` 3,57/168 = 0,02125 and `massa#0156` 7,52/12,8 = 0,5875. Recomputed with exact Decimal arithmetic, each is an exact half that rounds up, so the generator's values (94,2; 0,0213; 0,588) are right; the difference came from floating-point rounding in my script. No error value lies within 5 % of its answer.
- **Matka wording.** The fi and fi-easy texts now read "Liikkumiseen kuluu aikaa {t} s", and the en text reads "The movement takes {t} s". The physics is unchanged: steady speed is stated and t is the duration. No old phrasing is left in the matka variant. ("Hän kulkee matkan" remains in the aika variant, where it is correct.)
- **The rest of the diff.** The diff since round 1 (commit 33a95a1f) touches only these lines in this template. Contexts, error models, feedback and solutions are unchanged, so my round-1 checks of them still hold.
- **Hash.** 20ab545702aac615 at both start and end.
