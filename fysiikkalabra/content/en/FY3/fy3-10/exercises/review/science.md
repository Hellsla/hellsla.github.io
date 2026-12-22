VERDICT: PASS
CONTENT-HASH: 2df36472e10b6147

## Blocking

## Polish
- solutions.md:181 (fy3-10-L2-10, Conversion) — $T = 20 + 273.15 = 293\,\text{K}$ has no unit on the first terms — write $T = (20 + 273.15)\,\text{K} = 293\,\text{K}$.
- solutions.md:206 — the earlier polish item (balloons still available, chain rows) still stands.

## Checked
- The diff in L2-08 and L3-03 only moves the bar definition inside one formula. No number changed.
- New `fy3-10-L2-10`: $n = pV/(RT)$ with $T$ in kelvins.
- Recomputed: $n = 10^{5}\cdot168/(8.31\cdot293.15) = 6.90\cdot10^{3}\,\text{mol}$, which gives $10^{4}\,\text{mol}$. The extremes come to $4.24\cdot10^{3}$ and $1.00\cdot10^{4}\,\text{mol}$, both $10^{4}$.
- Distractors: the floor area gives $2.3\cdot10^{3}\,\text{mol}$, $T = 20$ gives $1.0\cdot10^{5}\,\text{mol}$ and $R = 0.0831$ gives $6.9\cdot10^{5}\,\text{mol}$. Each matches its decade and stated error, and exactly one option is correct.
- Reasons: only $n = pV/(RT)$ with $V = lwh$ and $T$ in kelvins is correct. The factor $293/20 = 14.6$ is right, and the $N$ versus $n$ feedback is correct.
- Reasonableness: $6.9\cdot10^{3}\,\text{mol} \cdot 29\,\text{g/mol} = 200\,\text{kg}$, and $1.2\,\text{kg/m}^3 \cdot 168\,\text{m}^3 = 202\,\text{kg}$. The two agree.
- answers.py: the asserts match the solution's reference and extremes.
- The hash was the same at the start and the end.
