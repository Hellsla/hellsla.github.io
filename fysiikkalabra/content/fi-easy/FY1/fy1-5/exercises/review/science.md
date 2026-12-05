VERDICT: FAIL
CONTENT-HASH: 8185d338086410e1

## Blocking
- content/fi-easy/FY1/fy1-5/exercises/exercises.json:279 (fy1-5-L2-09, option $10^{7}\,\text{s}$) — A: the named error does not give this option: converting hours to seconds twice gives $36\cdot3600\cdot3600\,\text{s} = 4{,}7\cdot10^{8}\,\text{s}$ (order $10^{9}$), not $10^{7}$. $10^{7}$ comes from multiplying by $3600$ and then once more by $60$ ($36\cdot3600\cdot60 = 7{,}8\cdot10^{6}\,\text{s}$). — Name that error ("kerrottu luvulla $3600$ ja vielä luvulla $60$"), or drop the diagnosis and keep the computed speed.

## Polish
- exercises.json:299 — $18\,\text{km/h}$ is an ordinary cycling speed, not "nopean pyöräilijän vauhti"; write "pyöräilijän vauhti".
- exercises.json (option $10^{4}$) — the feedback shows the needed speed ($50\,\text{km/h}$) but names no reasoning step that produces it; optional.

## Checked
- Recomputed in one script: $t = s/v = 180\,\text{km} / 5\,\text{km/h} = 36\,\text{h} = 1{,}30\cdot10^{5}\,\text{s}$, mantissa 1,3 → $10^{5}\,\text{s}$ (R1 holds).
- R2: $v = 4\ldots6\,\text{km/h}$ gives $1{,}08\ldots1{,}62\cdot10^{5}\,\text{s}$, all $10^{5}$; the range is realistic.
- Exactly one correct option and one correct reason, matching `answer`.
- $10^{3}\,\text{s}$: $17\,\text{min}$, $648\,\text{km/h}$ ≈ airliner, and $36\cdot60 = 2160\,\text{s}$ ($10^{3}$) from a minutes slip: right. $10^{4}$: $3{,}6\,\text{h} = 1{,}3\cdot10^{4}\,\text{s}$ right. $10^{7}$: $0{,}018\,\text{m/s} = 1{,}8\,\text{cm/s}$ right.
- Reasons: $sv$ unit km²/h right; $180 : 5$ gives hours right; $5\,\text{km/h} = 1{,}4\,\text{m/s}$, $5\,\text{m/s} = 18\,\text{km/h}$ right.
- Uniform motion stated in the task ("tasaisesti … etkä pidä taukoja"), so $s = vt$ applies; solved symbolically first.
- Diff L1-08, L1-09: only the unit now in LaTeX; no number changed.
- answers.py assertion matches; hash the same at start and end.
