VERDICT: PASS
CONTENT-HASH: f5028637d0bb907f

## Blocking
None.

## Polish
- Still open from the earlier rounds: liquid densities go up to 1,99 g/cm³. Such liquids exist, but common ones stop at about 1,8 g/cm³ (sulfuric acid). A top value of `1.85` would be closer to real liquids.

## Checked
Round 3 (delta since the version that passed with hash 20ab545702aac615). The template, the fi and en texts and the unit table are unchanged; only five fi-easy lines changed.
- **Principle line (four variants, fi-easy).** It now reads "Ratkaise ensin kysytty suure kaavasta symboleilla ja sijoita luvut vasta sitten". This is right (solve for the asked quantity in symbols first, then put the numbers in), and it says the same as fi ("ensin symbolein, vasta sitten luvut") and en ("first in symbols, then with numbers"). The old text said to solve "the symbols", which named the wrong thing.
- **Check line (`tilavuus`, fi-easy).** It now reads "Tarkista kertolaskulla: ρV ≈ m". The check is a multiplication and gives the mass back, as in fi and en.
- **Agreement of the languages.** I compared all fields of the three files side by side: formulas, rearrangements, units and placeholders agree.
- **Numbers.** The 20 hand tests and all 1 200 generated rows were recomputed with my own formulas in exact Decimal arithmetic (round half up): every answer and all 1 800 error values agree. `rutiini.py check` is ok.
- **Hash.** f5028637d0bb907f at both start and end.
