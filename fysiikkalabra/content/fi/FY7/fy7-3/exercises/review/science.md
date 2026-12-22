VERDICT: PASS
CONTENT-HASH: 1b3607514b20a50b
SCOPE: delta added-exercise from 61af862a9c150717 base 80871a5bf658

## Blocking

## Polish
- solutions.md L1-08 Kaava: the last row $B_\text{käämi} : B_\text{johdin} = B_\text{käämi}/B_\text{johdin}$ is a tautology (carried). Simplify it to $\dfrac{2\pi r N}{l}$.
- solutions.md L3-05 Kaava: $d_\text{m}$ is never named in Annettu (carried).
- solutions.md fy7-3-L1-09 Arvio päässä: $\mu_0 \approx 1\cdot10^{-6}$ gives $4\cdot10^{-3}\,\text{T}$, which the cut at 3 already puts in $10^{-2}$. "noin $10^{-3}\ldots10^{-2}$" is needlessly vague. Use $\mu_0 \approx 1{,}3\cdot10^{-6}$, which gives $5\cdot10^{-3}$ and a clear decade.

## Checked
- Added fy7-3-L1-09: the long-coil law $B = \mu_0 NI/l$ fits. The task says "pitkä käämi", and the solution states its condition (long compared with its thickness).
- Recomputed: $B = 5{,}03\cdot10^{-3}\,\text{T}$, giving $10^{-2}\,\text{T}$ (the cut at 3 and the $\sqrt{10}$ convention agree). R1: the mantissa 5,0 is outside 2,5…3,5. R2: $N = 450\ldots550$ and $l = 0{,}23\ldots0{,}28\,\text{m}$ give $4{,}04\ldots6{,}01\,\text{mT}$, the same decade.
- Distractors: dropping $N/l$ gives $2{,}5\cdot10^{-6}$, so $10^{-6}$. $25\,\text{m}$ gives $5{,}0\cdot10^{-5}$, so $10^{-4}$. $0{,}25\,\text{cm}$ gives $0{,}50\,\text{T}$, so $10^{0}$. All feedback numbers are right, and exactly one option is correct.
- The reasonableness claim ($\approx 100$ times Earth's $50\,\mu\text{T}$) is right.
- answers.py asserts run and pass. The hash was the same at the start and the end.
