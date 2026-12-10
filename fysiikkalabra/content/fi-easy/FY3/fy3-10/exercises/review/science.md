VERDICT: PASS
CONTENT-HASH: 37ae6d8a6964846e

## Blocking

## Polish
- exercises.json:392 (fy3-10-L2-10, third reason) — the premise "noin $6\cdot10^{23}$ molekyyliä" is itself far off (the room holds about $4\cdot10^{27}$). The feedback corrects only $N \ne n$. Add "huoneessa on $N = nN_\text{A} \approx 4\cdot10^{27}$ molekyyliä" so the wrong number does not linger.
- solutions.md:237 ff. (L2-10, Arvio päässä) — $V \approx 10^{2}$ for $168\,\text{m}^3$ gives $4\cdot10^{3}$, close to the decade boundary. Optionally keep $V \approx 2\cdot10^{2}$, which gives $8\cdot10^{3}$ directly. The precise calculation already settles it.

## Checked
- The diff in L2-02 and L3-03 only moves "$1\,\text{bar} = 100\,\text{kPa}$" inside one LaTeX span. No physics changed.
- Added L2-10: $n = pV/(RT)$ from $pV = nRT$, with $T$ in kelvins. Air is treated as an ideal gas at room conditions, which fits the lesson's stated range.
- I recomputed it in one script: $n = 10^{5}\cdot168/(8{,}31\cdot293{,}15) = 6{,}90\cdot10^{3}\,\text{mol}$, so $10^{4}$. The extremes give $4{,}24\cdot10^{3}$ ($105\,\text{m}^3$, $298\,\text{K}$) and $1{,}00\cdot10^{4}\,\text{mol}$ ($240\,\text{m}^3$, $288\,\text{K}$), the same decade. This agrees with answers.py.
- Distractors: the floor area $56$ gives $2{,}3\cdot10^{3}$ ($10^3$), $T = 20$ gives $1{,}0\cdot10^{5}$, and $R = 0{,}0831$ gives $6{,}9\cdot10^{5}$ ($10^6$). Each slip lands on its option, and $0{,}0831\,\text{bar·l/(mol·K)}$ is right. The ratio $293/20 = 14{,}6$ is right. Exactly one correct option and one correct reason.
- Järkevyys: $6{,}9\cdot10^{3}\,\text{mol}\cdot29\,\text{g/mol} = 200\,\text{kg}$, which agrees with $1{,}2\,\text{kg/m}^3\cdot168\,\text{m}^3 = 202\,\text{kg}$. It is an independent check.
- The hash was the same at the start and the end.
