VERDICT: PASS
CONTENT-HASH: 20cdd746575dd971
SCOPE: delta added-exercise from ccb612016d41f41b base 59cea5741c08

## Blocking

## Polish
- exercises.json:331 (fy3-8-L2-11) — a 1 km rail is in reality either jointed (25 m lengths) or welded and restrained, so it does not lengthen freely by half a metre. The answer is the free expansion $\alpha l_0\Delta T$ (a level-fitting C simplification). Optionally add "jos kisko pääsisi laajenemaan vapaasti" to the task, as the lesson's example states it ("Kansi saa laajentua vapaasti").
- exercises.json (L2-11, option $10^{1}$ feedback) — "Taulukon potenssi" refers to a table, but the task gives $\alpha$ directly. "Annetun kertoimen potenssi" would fit better.

## Checked
- Added fy3-8-L2-11 only (delta). $\Delta l = \alpha l_0\Delta T$ with $\Delta T = 40\,\text{K} < 100\,\text{K}$, so the condition the Periaate states is met.
- I recomputed it in one script: $\Delta l = 12\cdot10^{-6}\cdot1000\cdot40 = 0{,}48\,\text{m}$, so $10^{0}\,\text{m}$. $\Delta T = 30\ldots50\,\text{K}$ gives $0{,}36\ldots0{,}60\,\text{m}$, the same decade. This agrees with answers.py.
- Distractors: no $\Delta T$ gives $0{,}012$ ($10^{-2}$), $4\,\text{K}$ gives $0{,}048$ ($10^{-1}$), and $\alpha = 12\cdot10^{-5}$ gives $4{,}8\,\text{m}$ ($10^{1}$). Each slip lands on its option. The reason with $313\,\text{K}$ gives $3{,}76 \approx 3{,}8\,\text{m}$. Exactly one correct option and one correct reason.
- The solution itself flags that the head estimate rounded to powers of ten is off by a factor of ten and recomputes the value. Honest and correct.
- Järkevyys: $\alpha l_0 = 1{,}2\,\text{cm/K}$, "noin $1\,\text{cm}$". Correct.
- The hash was the same at the start and the end.
