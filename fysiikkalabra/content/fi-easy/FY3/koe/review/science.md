VERDICT: PASS
CONTENT-HASH: 13b36b1ee92b66ca

Delta review of the four changed lines only (rounding in fy3-k4 a and fy3-k6 d), after the version that passed (197cb827194b98f6). The rest of the exam was not reviewed again.

## Blocking
None.

## Polish
1. fy3-k6 d: "Annettu" still gives $\Delta t = 7{,}6\,\text{min}$, while "Muunnokset" now uses $7{,}61$. Using $7{,}61\,\text{min}$ in both would show where the third digit comes from (the intersection of the lines: $7{,}612\,\text{min}$). The physics and the result are unaffected.
2. fy3-k4 a: the rounded terms $20 + 400 + 503$ add up to $923$, not $922$. The result is right, because it comes from unrounded values ($922{,}5\,\text{kJ}$); one decimal in the terms would remove the apparent mismatch.

Not re-examined: the other polish items of the previous report. Its fy3-k4 a remark about "920 kJ" and three significant figures is resolved.

## Checked
- The diff against the reviewed version has exactly four changed lines: solutions.md k4 a (answer) and k6 d (conversion), and the matching rubric details in tasks.json. answers.py and figures.py are unchanged.
- fy3-k4 a, recomputed from the task data: 20.06 + 399.6 + 502.8 = 922.46 kJ, so 922 kJ. Three significant figures now agree with the answer and with the mass 1.20 kg. The answer field (922 kJ, 2 %) still accepts 920 kJ. Parts b and c already use 922 kJ: 47.7 %, range 45.6–50.1 %.
- fy3-k6 d, recomputed: slope 7.925 °C/min, lines meet at 7.612 min = 456.7 s; 7.61 · 60 = 456.6, so 457 s is right (7.6 · 60 gave 456 s). P = 276.7 W, Q = 126.4 kJ, s = 316 kJ/kg, reported as 320 kJ/kg with two figures. The reading 7.6 min gives the same 316 kJ/kg, so a student loses nothing.
- The graph reading in k6 b and the figure keep 7.6 min, which suits the reading precision. The rubric, solution and answer fields agree.
- Numbers and units are the same in fi, en and fi-easy.
- `practice.py check FY3/koe`: OK (7 tasks, 120 points). The hash was the same at the start and the end.
