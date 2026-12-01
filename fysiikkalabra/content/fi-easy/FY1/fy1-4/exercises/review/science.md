VERDICT: FAIL
CONTENT-HASH: 850d3e8effd113c3

## Blocking
- exercises/solutions.md:249 — (A) L2-09 Mallivastaus c): with the new $T_1 = 7{,}3\,{}^\circ\text{C}$ the model gives at 10 h $7{,}3 + 1{,}517 \cdot 4 = 13{,}37 \approx 13{,}4\,{}^\circ\text{C}$, not $13{,}3$ (13,3 was the old value from $T_1 = 7{,}2$). Fix: "klo $10$ lämpötilan $13{,}4\,{}^\circ\text{C}$ (mitattu $13{,}5\,{}^\circ\text{C}$)". The sentence "ero enintään $0{,}2\,{}^\circ\text{C}$" then stays true (largest difference 0,1).

## Polish
- exercises.json:511 and solutions.md:197 — L3-05 "Suorat eivät kulje mittauspisteiden kautta". The steeper line passes $0{,}01\,\text{m}$ from $(4{,}0\,\text{s};\ 2{,}30\,\text{m})$ and the shallower $0{,}01\,\text{m}$ from $(3{,}0\,\text{s};\ 1{,}80\,\text{m})$, so on paper both touch a point. It also implies a rule that the guardrails reject (a line may pass through a point). Fix: drop the sentence.
- solutions.md:205 — L3-05 "hajonta noin $\pm 0{,}2\,\text{m}$ eli muutama prosentti koko noususta": $0{,}2/2{,}75 \approx 7\,\%$. The real check is $2 \cdot 0{,}2\,\text{m} / 5\,\text{s} = 0{,}08\,\text{m/s}$, which equals $\Delta k$. Fix: say that.

## Checked
- Hash 850d3e8effd113c3 at the start and the end. Diff only. answers.py was rerun, and every value matches the json in both fi-easy and fi (answer, unit, tolerance and data rows are identical).
- L2-02: the least-squares fit is $s = 0{,}794t + 0{,}52$, giving $6{,}87\,\text{m}$ at 8,0 s. By-eye lines with $k = 0{,}75\ldots0{,}85$ give $6{,}67\ldots7{,}12\,\text{m}$, inside tolerance 0,06 ($6{,}5\ldots7{,}3$). The solution's line through (1,0; 1,3) and (6,0; 5,3) agrees with the fit (5,29 at 6 s) and has 3 points above and 3 below. The extrapolation assumption is stated in the task.
- L2-09: the least-squares fit of the points at 6–12 h is $T = 1{,}52t - 1{,}83$, which gives 7,29 and 16,41 at 6 h and 12 h, so 7,3 and 16,4 are correct readings. $k = 1{,}517\,{}^\circ\text{C/h} \to 1{,}5$. The values 10,3, 22,5 and $-1{,}8\,{}^\circ\text{C}$ are recomputed and correct. The part a) wording (points not joined) follows the guardrail.
- L3-05: $k_\text{max} = 0{,}58$, $k_\text{min} = 0{,}42$, $k = 0{,}50$, $\Delta k = 0{,}080\,\text{m/s}$, which gives 16 %. The least-squares slope 0,51 lies inside the interval. Both lines have points on each side of them. The solution says the interval is an estimate, not a guarantee.
- L3-03 Järkevyys: "virhe" → "epävarmuus" is correct and no numbers changed.
- Teacher-approved figures were not re-judged.
