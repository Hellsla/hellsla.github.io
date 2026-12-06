VERDICT: PASS
CONTENT-HASH: 6ae4cd34f5979f28

## Blocking

## Polish

## Checked
- Round 2 blocking 1 fixed: the $10^{7}$ option now says about $0.08\,\text{km/h}$; $36\cdot3600\cdot60\,\text{s} = 7.8\cdot10^{6}\,\text{s} = 2160\,\text{h}$ and $180/2160 = 0.083\,\text{km/h}$. Right.
- Round 2 blocking 2 fixed: reason 4 now says $5\,\text{m/s} = 18\,\text{km/h}$ gives about $10\,\text{h}$ ($3.6\cdot10^{4}\,\text{s}$), under a third of $36\,\text{h}$ ($0.28$), and that it rounds to the same power of ten by chance (mantissa 3.6 ≥ 3 → $10^{5}$). Matches the course's rounding rule.
- Round 2 polish fixed: the solution's reasonableness check now says "a $180\,\text{km}$ walk".
- Recomputed in one script: $t = s/v = 36\,\text{h} = 1.30\cdot10^{5}\,\text{s}$ → $10^{5}$, the one correct option. R1 holds (1.3). R2: $v = 4\ldots6\,\text{km/h}$ gives $1.08\ldots1.62\cdot10^{5}\,\text{s}$, all $10^{5}$; the range is defensible for steady walking.
- Option $10^{3}$: $36\cdot60 = 2160\,\text{s}$ → $10^{3}$ (hours converted with 60); $180\,\text{km}/1000\,\text{s} = 648\,\text{km/h}$ ("about 650"). Right.
- Option $10^{4}$: $50\,\text{km/h}$ → $3.6\,\text{h} = 1.3\cdot10^{4}\,\text{s}$ → $10^{4}$. Right. Each wrong option names one reasoning error and computes its consequence.
- Reasons: exactly one correct ($t = s/v$, then h → s); $t = sv$ (unit km²/h) and "km : km/h gives seconds" feedback right.
- answers.py: R1/R2 assertions match the solution's numbers; the script runs.
- Options are short powers of ten and the reasons one-sentence texts: they fit 360 px.
- Hash with --exercises --lang en at the start and the end: 6ae4cd34f5979f28.
