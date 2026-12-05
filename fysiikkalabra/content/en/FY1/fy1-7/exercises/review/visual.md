VERDICT: FAIL
CONTENT-HASH: a4c1f653421868ab

## Blocking
- [Major] content/en/FY1/fy1-7/exercises/exercises.json (fy1-7-L1-10 feedback) and solutions.md (## fy1-7-L1-10: Assumptions, Closer calculation, Reasonableness) — the English text uses the Finnish decimal comma in LaTeX: $0{,}06\,\text{kg/m}^3$, $1{,}29$, $5{,}6$, $1{,}8\cdot10^{5}$, $2{,}5\ldots3{,}5\,\text{m}$, $1{,}226$, $2{,}3\cdot10^{2}$. The page shows "2,5 … 3,5 m" and "1,2 … 1,29 kg/m³" beside "1.96" elsewhere in the set (fy1-7-open-exercises-1280-9). Mixed decimal marks in a new English text are a clear editorial and typography error, and in a range like "1,2…1,29" the comma reads as a list. Fix: decimal point throughout the English text (`{,}` → `.`); keep the rest.

## Polish
- [Minor] fy1-7-L1-10 solution — blank lines between the bold blocks differ from the other new tasks; harmless.
- [Minor] feedback of $10^{3}\,\text{kg}$ — "four times the MAFY value" ($5.6/1.29\approx4.3$) fine.

## Checked
- delta: opened fy1-7-open-exercises-1280-9 (reasonableness block with the commas visible). Other parts of the exercise are text-checked in the packet; captures are current for this hash.
- Units upright with thin space, answer box intact, options short and fit 360 px; the only defect is the decimal comma.

## Scores
illustrations 5 · typography 3 · Finnish 3 · accessibility 5
