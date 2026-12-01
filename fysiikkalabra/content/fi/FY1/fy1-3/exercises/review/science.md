VERDICT: FAIL
CONTENT-HASH: 422823d565ff9ac4

## Blocking
- content/fi/FY1/fy1-3/exercises/exercises.json:313 and solutions.md:223 — A. These lines claim that "sarjojen sisäinen hajonta (0,4 s ja 0,3 s) on yli viisinkertainen eroon verrattuna". From the data table, the heavy series runs from 14,2 s to 14,5 s, so its range is 0,3 s, which is exactly 5 × 0,06 s, not more. The text also calls the full range "hajonta", but the lesson estimates hajonta as half the range (0,2 s and 0,15 s). — Use the lesson's measure: "vaihteluvälin puolikkaat ($0{,}2\,\text{s}$ ja $0{,}15\,\text{s}$) ovat yli kaksinkertaisia eroon verrattuna". Or keep the full ranges, call them "vaihteluväli" and write "vähintään viisinkertainen". Make the same change in both places.

## Polish
- content/fi/FY1/fy1-3/exercises/solutions.md:105 — L3-01 says "kaksi merkitsevää numeroa kuten viiveissä", but the computed error 0,06 s has one significant figure. Two figures are defensible because the delays and the reading are given to hundredths. — Give that as the reason.
- content/fi/FY1/fy1-3/exercises/exercises.json:313 — the new sentence comes before "Se ei kuitenkaan todista", so "Se" now seems to point to the spread rather than to the undetected difference. — Write "Tämä ei kuitenkaan todista…".

## Checked
- I recomputed everything in one script, with these results:
  - L3-01: Δt_sys = τ₂ − τ₁ = −0,06 s, t_oikea = 3,50 s, ε = −1,714 % → −1,7 %. This matches answers.py, and the sign is right (the start delay shortens the reading and the stop delay lengthens it). Using the reading 3,44 s as the denominator gives −1,744 %, also inside the 3 % tolerance.
  - L3-03: 80,5 mm = 8,05 cm and 0,0809 m = 8,09 cm. The mean is 8,06 cm, so Δx_sys = 0,06 cm (matches answers.py). The half-range is 0,025 cm, and 0,06/0,025 = 2,4, so "noin kaksi kertaa" and "selvästi suurempi" are right.
  - L3-06 (formerly L2-09): t = 730 km / c = 2,435 ms, Δt/t = 0,002464 %, c·60 ns = 18 m. The numbers and tolerance are unchanged; only the id and level moved. A multi-part data and reasoning task fits level 3.
  - L2-08: the means are 71,5/5 = 14,30 s and 71,8/5 = 14,36 s, so the difference is 0,06 s, a third of 0,2 s. Exactly one option is correct, and each distractor's feedback is right.
- The L3-03 solution now has the conversions step and a part b). Its Kaava step adds the half-range formula with the lesson's symbols.
- The level counts still meet the minimums after one task moved from level 2 to level 3.
- The hash was 422823d565ff9ac4 at the start and at the end.
