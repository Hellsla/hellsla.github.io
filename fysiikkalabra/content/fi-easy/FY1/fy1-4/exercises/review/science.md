VERDICT: PASS
CONTENT-HASH: 9f5ab9a2b1cf69c6

## Blocking

## Polish
- exercises.json L3-05 — The shallower given line, $s = 0{,}95\,\text{m} + 0{,}42\,\tfrac{\text{m}}{\text{s}}\,(t - 1{,}0\,\text{s})$, passes $0{,}45\,\text{m}$ below the point $(6{,}0\,\text{s};\ 3{,}50\,\text{m})$. That is more than the band's half-width elsewhere (about $0{,}2\,\text{m}$), so this "edge" is generous at the right end. Calling the result an estimate makes this acceptable. Optional fix: move the end point to about $(6{,}0\,\text{s};\ 3{,}15\,\text{m})$. That gives $k_\text{min} = 0{,}44$ and about $14\,\%$. If you do, update answers.py, the answer and the solution together.

## Checked
- Delta only. Hash 9f5ab9a2b1cf69c6 at the start and the end. I reran answers.py. Every changed answer matches exercises.json in both fi-easy and fi (answer, unit, tolerance and data rows are identical). The other differences are rounding inside tolerance (L2-04, L3-01, L2-09 1,517 vs 1,5167).
- My previous Blocking item is resolved. L2-09 c) now gives $13{,}4\,{}^\circ\text{C}$ at 10 h (recomputed 13,37). At 8 h it gives 10,33 → 10,3, at 16 h 22,47 → 22,5 and at 0 h −1,8. "Ero enintään $0{,}1\,{}^\circ\text{C}$" is true.
- L2-09: the least-squares fit of 6–12 h is $T = 1{,}52t - 1{,}83$. At 6 h it gives 7,29 and at 12 h 16,41, so the readings 7,3 and 16,4 from the line are right. $k = 9{,}1/6 = 1{,}517 \to 1{,}5\,{}^\circ\text{C/h}$. Part a) follows the guardrail: the points are marked separately and not joined.
- L2-02 (new data): the least-squares fit is $s = 0{,}794t + 0{,}52$, which gives $6{,}87\,\text{m}$ at 8,0 s. The solution's line, $0{,}80t + 0{,}50$, has residuals $0/-0{,}1/+0{,}2/-0{,}1/+0{,}1/-0{,}1$. Points lie on both sides and the line is near all of them, so it is a fair by-eye line. Its 6,9 m lies inside tolerance 0,06 (6,5…7,3). The extrapolation assumption is stated.
- L3-05: $k_\text{max} = 2{,}90/5{,}0 = 0{,}58$ and $k_\text{min} = 2{,}10/5{,}0 = 0{,}42$. That gives $k = 0{,}50$, $\Delta k = 0{,}080\,\text{m/s}$ and $16\,\%$. The least-squares slope 0,51 lies inside 0,42…0,58. Both given lines have measured points on each side, as the task states. My earlier Polish items are resolved: no "never through points" rule, and the Järkevyys now compares the spread (about 7 %) and the band width (about 15 %) correctly.
- L3-05 says plainly that the interval is an estimate and no guaranteed limit (guardrail "Showing uncertainty"). Half the difference is used as the uncertainty, consistently in the task, the solution and answers.py.
- L3-03 Järkevyys: "virhe" → "epävarmuus" is correct and no numbers changed.
- Teacher-approved figures were not re-judged.
