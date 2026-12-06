VERDICT: FAIL
CONTENT-HASH: 7ae2c6e27a01a6ef

## Blocking
- content/fi-easy/FY1/fy1-5/exercises/exercises.json:279 (fy1-5-L2-09, option $10^{7}\,\text{s}$) — A: the implied speed is wrong. $180\,\text{km}$ in $10^{7}\,\text{s} = 2780\,\text{h}$ is $0{,}065\,\text{km/h}$; in the computed $7{,}8\cdot10^{6}\,\text{s} = 2160\,\text{h}$ it is $0{,}083\,\text{km/h}$; neither is "noin $0{,}03\,\text{km/h}$". — Write "noin $0{,}07\,\text{km/h}$" (or $0{,}08$ if computed from $7{,}8\cdot10^{6}\,\text{s}$).
- exercises.json:299 (fourth reason, $5\,\text{m/s}$) — A: $t = 3{,}6\cdot10^{4}\,\text{s}$ has mantissa 3,6, over 3, so by the glossary's own rule (*suuruusluokka*: a over about 3 → $10^{n+1}$) its order is $10^{5}$, not option $10^{4}$; $\log_{10}(3{,}6\cdot10^{4}) = 4{,}56$. The feedback teaches the wrong rounding in a rounding task. — Drop "johtaisi vaihtoehtoon $10^{4}\,\text{s}$" and say the consequence: "$t = 3{,}6\cdot10^{4}\,\text{s} = 10\,\text{h}$, vain kolmasosa oikeasta ajasta" (it lands near the 10⁴/10⁵ boundary, so it diagnoses no option).

## Polish

## Checked
- Round-1 blocker: option $10^{7}$ now names the right slip ($\cdot3600\cdot60$: $36\cdot3600\cdot60 = 7{,}8\cdot10^{6}\,\text{s}$, order $10^{7}$: right); only its speed number is wrong (above).
- Round-1 polish fixed: "tavallisen pyöräilyn vauhti" for $18\,\text{km/h}$; option $10^{4}$ now names the error (car speed $50\,\text{km/h}$ taken as walking speed).
- Recomputed: $t = 180/5 = 36\,\text{h} = 1{,}30\cdot10^{5}\,\text{s}$, mantissa 1,3 → $10^{5}$; R1 holds.
- R2: $4\ldots6\,\text{km/h}$ → $1{,}08\ldots1{,}62\cdot10^{5}\,\text{s}$, all $10^{5}$; range realistic.
- $10^{3}$: $17\,\text{min}$, $648\,\text{km/h}$ ≈ airliner, $36\cdot60 = 2160\,\text{s}$: right. $10^{4}$: $3{,}6\,\text{h} = 1{,}3\cdot10^{4}\,\text{s}$: right.
- One correct option and one correct reason; $sv$ → km²/h right; $180 : 5$ gives hours right; $5\,\text{km/h} = 1{,}4\,\text{m/s}$ right.
- Uniform motion stated in the task; solution solves $t = s/v$ symbolically first; inside FY1 scope.
- L1-08, L1-09 diffs only put units in LaTeX; answers.py assertion matches.
- Options short, fit 360 px; hash the same at start and end.
