VERDICT: PASS
CONTENT-HASH: 44dd5fe99e25330a
SCOPE: delta added-exercise from bc53e2d35d35e80e base 80871a5bf658

## Blocking

## Polish
- solutions.md fy7-13-L1-10 Tarkempi lasku and option feedbacks — the substitutions $633 \cdot 10^{-9} \cdot 2{,}0 : (\ldots)$ in the feedbacks still carry no units, and the solution gives $\lambda L$ and $d$ on separate rows without one substitution row of $\Delta y = \lambda L : d$ — write $\Delta y = \dfrac{633\cdot10^{-9}\,\text{m} \cdot 2{,}0\,\text{m}}{2{,}0\cdot10^{-4}\,\text{m}}$ (carried from round 1).
- exercises.json fy7-13-L1-10, $10^{1}$ feedback — with $\lambda = 633\,\mu\text{m} > d$ there would be no first-order maximum at all — one clause would make the feedback physically complete (carried).

## Checked
- Round-1 Blocking fixed: the Kaava symbolein now starts from $d\sin\theta = k\lambda$, uses $\sin\theta \approx \tan\theta = y_k : L$ under the stated small-angle condition, gets $y_k = k\lambda L : d$ and then $\Delta y = y_{k+1} - y_k = \lambda L : d$. This is the lesson's own notation and law.
- Small angle confirmed: $\Delta y : L \approx 0{,}003$.
- Recomputed: $\Delta y = 6{,}33\cdot10^{-3}\,\text{m}$, giving $10^{-2}\,\text{m}$ under both the cut at 3 and the cut at $\sqrt{10}$. R1: the mantissa 6,33 is outside 2,5…3,5. R2: $L = 1{,}5\ldots2{,}5\,\text{m}$ gives $4{,}75\ldots7{,}91\,\text{mm}$, the same decade.
- "yli 3" now matches the sister tasks.
- Distractors: $d$ read as metres gives $6{,}33\cdot10^{-6}$, so $10^{-5}$. $d = 2{,}0\,\text{mm}$ gives $6{,}33\cdot10^{-4}$, so $10^{-3}$. λ read as µm gives $6{,}33\,\text{m}$, so $10^{1}$. Every one is unambiguous under both conventions, its feedback number is right, and exactly one option is correct.
- answers.py runs and its asserts pass. The hash was the same at the start and the end.
