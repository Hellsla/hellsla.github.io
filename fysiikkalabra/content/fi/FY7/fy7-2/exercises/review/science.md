VERDICT: PASS
CONTENT-HASH: b9882c7e7bed8b24

## Blocking

## Polish
- solutions.md L3-03 (r_α : r_p) Kaava — the chain goes from $qvB = mv^2/r$ to $r = \tfrac{1}{B}\sqrt{2mU/q}$ without the rows $v = \sqrt{2qU/m}$ and $r = mv/(qB)$ that L3-01 shows (carried). — Add the two rows.

## Checked
- Delta: only fy7-2-L2-11 was added (exercises.json, solutions.md, answers.py). The four pick-* figures are teacher-approved and not mine to judge.
- L2-11 model: $eU = \tfrac12 mv^2$, then $evB = mv^2/r$, so $r = \tfrac1B\sqrt{2mU/e}$. Derived symbolically before any numbers. Conditions stated: start from rest, homogeneous field, $v \perp B$, nonrelativistic ($v/c = 3{,}4\,\%$).
- Recomputed: $v = 1{,}027\cdot10^{7}\,\text{m/s}$, $r = 5{,}84\cdot10^{-2}\,\text{m}$, giving $10^{-1}\,\text{m}$ (the cut at 3 and the $\sqrt{10}$ convention agree). R2: $B = 0{,}95\ldots1{,}05\,\text{mT}$ gives $5{,}56\ldots6{,}15\cdot10^{-2}\,\text{m}$, the same decade. R1: the mantissa 5,8 is outside 2,5…3,5.
- Distractors recomputed: mT taken as T gives $5{,}8\cdot10^{-5}\,\text{m}$, so $10^{-4}$. The proton mass gives $2{,}50\,\text{m}$, so $10^{0}$. Rounding 5,8 down gives $10^{-2}$. Each lands in its option under both conventions, and each feedback is right.
- Reasons: $v = eU/m$ gives $5{,}28\cdot10^{13}\,\text{m/s}$ and $r = U/B = 3{,}0\cdot10^{5}\,\text{m}$, both right. $r \propto \sqrt m$ is right. Exactly one correct choice and one correct reason.
- The head estimate ($2eU \approx 10^{-16}\,\text{J}$, $v \approx 10^{7}\,\text{m/s}$, $r \approx 0{,}06\,\text{m}$) is sound. The notation $r = mv : (eB)$ matches the lesson's $r = mv : (|q|B)$.
- answers.py asserts run and pass. The hash was the same at the start and the end.
