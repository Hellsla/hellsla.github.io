VERDICT: PASS
CONTENT-HASH: d972efe1d484b07f

## Blocking
- none

## Polish
- solutions.md:182 — the guardrail's set phrase is "puoleksi pienimmästä asteikkovälistä"; here the task fixes the reading to half a millimetre, so "puoleksi lukematarkkuudesta" is the right basis (the scale division is $1\,\text{mm}$, line 180) — optional: add "(viivain luetaan puolen millimetrin tarkkuudella)" so the reader sees where $0{,}5\,\text{mm}$ comes from.

## Checked
- Delta fy1-1-L2-07 (solutions.md:182): the old text said "half the smallest division" (that would be $0{,}5\,\text{mm}$ for a $1\,\text{mm}$ ruler) but gave $0{,}25\,\text{mm}$; the new text takes half of the reading resolution $0{,}5\,\text{mm}$ = $0{,}25\,\text{mm}$, so the number now matches what the text says (an A-class inconsistency removed).
- The $0{,}5\,\text{mm}$ matches the task text (exercises.json:276 "luki tuloksen puolen millimetrin tarkkuudella") and the Annettu line (solutions.md:172).
- Recomputed by script: $0{,}5/2 = 0{,}25\,\text{mm}$; $0{,}25\,\text{mm}/300 = 8{,}3\cdot10^{-4} \approx 0{,}001\,\text{mm}$; $d = 30{,}6\,\text{mm}/300 = 0{,}102\,\text{mm} \to 0{,}10\,\text{mm}$; all unchanged and consistent.
- Same wording and numbers as the Finnish set (content/fi, solutions.md:182).
- Guardrail kept: the text calls this only the reading's share and says other error sources (hand-pressed stack, scatter about $\pm0{,}3\,\text{mm}$) make the total uncertainty larger.
- No answer, unit, tolerance or answers.py line changed.
