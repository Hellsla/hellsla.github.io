VERDICT: PASS
CONTENT-HASH: f65f193ec6270d68

## Blocking

## Polish

## Checked
- Round-2 blocker 1 fixed: option $10^{7}\,\text{s}$ (exercises.json:279) now gives $0{,}08\,\text{km/h}$; recomputed $180\,\text{km} : (7{,}8\cdot10^{6}\,\text{s} = 2160\,\text{h}) = 0{,}083\,\text{km/h}$: right, and $36\cdot3600\cdot60 = 7{,}78\cdot10^{6}\,\text{s}$ right.
- Round-2 blocker 2 fixed: the $5\,\text{m/s}$ reason (exercises.json:299) no longer claims option $10^{4}$; $180\,\text{km} : 5\,\text{m/s} = 3{,}6\cdot10^{4}\,\text{s} = 10\,\text{h}$, $10/36 = 0{,}28$ "alle kolmasosa": right; "vaikka tulos sattuisi pyöristymään samaan kymmenpotenssiin" is true (mantissa 3,6 → $10^{5}$), so the feedback now judges the reasoning, not the rounding.
- Recomputed: $t = s/v = 36\,\text{h} = 1{,}30\cdot10^{5}\,\text{s}$, mantissa 1,3 → $10^{5}$; R1 holds.
- R2: $v = 4\ldots6\,\text{km/h}$ → $1{,}08\ldots1{,}62\cdot10^{5}\,\text{s}$, all $10^{5}$; range defensible for walking.
- Distractors each name an error with a right consequence: $10^{3}$ ($\cdot60$ instead of $\cdot3600$, $2160\,\text{s}$; $648\,\text{km/h}$ ≈ airliner), $10^{4}$ (car speed $50\,\text{km/h}$ → $3{,}6\,\text{h} = 1{,}3\cdot10^{4}\,\text{s}$), $10^{7}$ (double conversion).
- Exactly one correct option and one correct reason; $sv$ → $\text{km}^2/\text{h}$ and $180 : 5$ in hours right.
- Solution: $t = s/v$ symbolic first, rounding rule stated, range check; uniform motion stated in the task; FY1 scope.
- answers.py runs, its R1/R2 assertion matches my values; L1-08, L1-09 diffs only put units in LaTeX.
- Options and reasons short enough for 360 px.
- Hash the same at start and end.
