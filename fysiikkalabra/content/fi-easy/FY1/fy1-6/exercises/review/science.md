VERDICT: PASS
CONTENT-HASH: fbfcc5c6075f9d9d

## Blocking

## Polish
- content/fi-easy/FY1/fy1-6/exercises/solutions.md (fy1-6-L1-10, Oletukset) — "Ajan mittaustulos voi olla välillä $1{,}95\ldots2{,}05\,\text{s}$" still reads the given $2{,}0\,\text{s}$ as a measurement; optional "jos aika on mitattu" (carried from round 1, C).

## Checked
- Round-1 polish handled: the $s = \tfrac12 g t^2$ height remark ("matka noin $20\,\text{m}$") is gone from L1-10; nothing beyond $v = g t$ is used.
- L1-10 recomputed: $v = 9{,}81\cdot2{,}0 = 19{,}6\,\text{m/s}$, mantissa 1,96 → $10^{1}$; R1 holds; R2: $t = 1{,}95\ldots2{,}05\,\text{s}$, $g = 9{,}81\ldots10\,\text{m/s}^2$ → $19{,}1\ldots20{,}5\,\text{m/s}$, all $10^{1}$; ranges defensible.
- L1-10 distractors each name an error with right consequences: $t/g = 0{,}20\,\text{m/s}$; $v \approx t$ ($g \approx 1\,\text{m/s}^2$); $1962\,\text{cm/s}$ read as m/s; $10^{3}\,\text{m/s} = 3600\,\text{km/h}$, faster than sound. Exactly one correct option; $19{,}6\,\text{m/s} = 70{,}6\,\text{km/h}$.
- Conditions in every task: from rest and no air resistance (or vacuum, Moon, airless planet) wherever $v = g t$ is used; L2-03 uses $\Delta v = g\,\Delta t$ without rest, as the brief teaches.
- All 19 numeric answers recomputed in one script and equal answers.py (e.g. L2-05 slope $9{,}74$, L2-06 $t_0 = 0{,}20\,\text{s}$, L2-07 $9{,}82\,\text{m/s}^2$, L3-04 $62{,}0\,\%$, L3-05 $0{,}15\,\text{s}$, L1-09 $4{,}87\,\text{m/s}$ with MAFY $1{,}622\,\text{m/s}^2$).
- Multiple choice (L1-06, L1-07, L2-08 with reasons): one correct option and one correct reason each; feedback physics right (mass-independence in vacuum, $g$ as rate of change of speed).
- L2-07: mean speed over the gate = speed at mid-interval for constant acceleration; clock offset cancels in $t_2 - t_1$: right.
- Solutions symbolic first, rounding reasons right, checks are real checks; notation as in the brief; inside FY1 scope.
- Options short, fit 360 px; hash the same at start and end.
