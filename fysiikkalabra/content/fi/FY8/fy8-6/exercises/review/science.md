VERDICT: PASS
CONTENT-HASH: b6ea210b3a13cc30

## Blocking

## Polish
- lessons/FY8/fy8-6/answers.py:26 (fy8-6-L2-09) — the comment still ends "-> 517 nm", but the solution now answers $\approx 520\,\text{nm}$ to two significant figures. The stored answer 517 with tolerance 0,03 still accepts 520 (−0,6 %) — change the comment to "-> 520 nm (2 sig. figs)".
- exercises/solutions.md (fy8-6-L2-09) — the line crosses $U_\text{k} = 2{,}30\,\text{V}$ exactly at the grid crossing $5{,}8$ ($4{,}6 + 2{,}4 \cdot 0{,}50$), so a reading of $5{,}80$ and three figures could also be defended. Two figures is acceptable for a value read off a graph.

## Checked
- Hashes b6ea210b3a13cc30 at the start and at the end. This was a delta review of the diff.
- L2-09: $c/f = 516{,}9\,\text{nm}$ at $5{,}8 \cdot 10^{14}\,\text{Hz}$, so $\approx 520\,\text{nm}$ (two figures). That is green. The check value $\tfrac{hc}{e \cdot 2{,}30\,\text{V}} = 539{,}1\,\text{nm}$ is right. A student who rounds to 517 or 520 stays inside the tolerance.
- L1-04 Järkevyys: the red edge of the visible band (700 nm) is $1{,}77\,\text{eV} \approx 1{,}8\,\text{eV}$, and GaAs has $1{,}42\,\text{eV}$, giving $873\,\text{nm}$. The new "näkyvän valon punaisen reunan" is more exact than the old "punaisen valon".
- L1-06 (470 nm): $\tfrac{hc}{e\lambda} = 2{,}638\,\text{V}$, and the chapter's blue value is $2{,}52\,\text{V}$, a gap of $0{,}12\,\text{V}$. "Tämän luvun aineistoissa … noin 0,1 V" is correct and no longer stated as a general rule.
- L2-06 text: b) now asks for a reason from the definition of the threshold voltage, and c) states that the deviation shows only the size of the error. Both are correct; Salla's deviation of $+3{,}65\,\%$ was recomputed. The answer is unchanged.
- No answer, unit or tolerance in exercises.json changed.
