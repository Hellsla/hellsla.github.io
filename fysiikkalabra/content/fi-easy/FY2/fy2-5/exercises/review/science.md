VERDICT: FAIL
CONTENT-HASH: 85adf0872ace1df6

## Blocking
- solutions.md:291–305 (fy2-5-L1-10) — the solution ends at **Vastaus** and has no **Järkevyys** step. The extremes sentence in "Tarkempi lasku" tests the sensitivity to the assumptions, not whether the result is physically reasonable. CLAUDE.md rule 7, step 7, requires that check, and every other solution in the set has one. — Add a Järkevyys line, e.g. "Tulos on järkevä: luvun *Energian muuntuminen ja yksikkö joule* mukaan bensiinitankin energia on noin $1{,}6\,\text{GJ} = 1600\,\text{MJ}$." The extremes sentence can move there.

## Polish
- exercises.json:128 (correct-option feedback) — "megajoulejaa" is a typo for "megajouleja". Also, 38 kg · 40 MJ/kg = 1520 MJ, not "noin 1600 MJ": use $43\,\text{MJ/kg}$ or write "noin $1500\ldots1600\,\text{MJ}$".
- exercises.json:133 — "öljytynnyrin luokkaa": an oil barrel is 159 l, so 500 l is about three barrels. — Write "muutaman öljytynnyrin verran".

## Checked
- Hash 85adf0872ace1df6 at the start and the end (`--exercises --lang fi-easy`).
- Delta only: fy2-5-L1-10 (new).
- Recomputed in one script with E = HρV: 43,4 · 0,75 · 50 = 1627,5 MJ, so the order of magnitude is 10^3 MJ. The extremes give 1250 and 2031 MJ, also 10^3.
- Distractors: 5 l gives 163 MJ → 10^2; 500 l gives 1,63·10^4 MJ → 10^4; the mass in grams gives 1,63·10^6 MJ → 10^6. Exactly one option is correct, and each feedback names its error correctly.
- H = 43,4 MJ/kg (MAFY) differs from the lesson table's 43 MJ/kg only by rounding (P9). The value is given in the task, and m = ρV is an FY1 prerequisite.
