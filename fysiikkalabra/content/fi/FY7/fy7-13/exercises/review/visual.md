VERDICT: FAIL
CONTENT-HASH: ee4d5013c66598b4

## Blocking
- [Major] solutions.md fy7-13-L1-10 Tarkempi lasku (also exercises.json correct and wrong-choice feedback) — the calculation is written "$\Delta y$: $633\cdot10^{-9}\cdot2{,}0:(2{,}0\cdot10^{-4})$, eli …": a quantity followed by a colon and a bare unitless expression, with the colon also meaning division in the same line, so it can be read as $\Delta y : 633\ldots$; no symbolic-to-substitution chain, no units — the notation is ambiguous and breaks the house order (formula → substitution with units → result) — write "$\Delta y = \dfrac{\lambda L}{d} = \dfrac{633\,\text{nm}\cdot 2{,}0\,\text{m}}{0{,}20\,\text{mm}} = 6{,}3\cdot10^{-3}\,\text{m}$" and the same form in the feedback strings.

## Polish
- [Minor] same solution — "yli $3{,}5$, joten luku pyöristyy ylöspäin" but the rest of the set and the Periaate use the limit $3$ — use $3$ here too (or state the rule once).
- [Minor] feedback for $10^{-5}\,\text{m}$ gives "$(0{,}20)$" without unit — write $0{,}20\,\text{m}$ to match the misreading.

## Checked
- fy7-13-open-exercises-1280-9: new task 1-10 solution (rows, layout, units) opened; layout ok, defect is the notation in Tarkempi lasku. Choices read from packet.

## Scores
illustrations 4 · typography 3 · Finnish 4 · accessibility 5
