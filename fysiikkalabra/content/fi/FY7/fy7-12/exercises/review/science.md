VERDICT: PASS
CONTENT-HASH: 58f7a87d9ecb4c08
SCOPE: delta added-exercise from 8f2ecbbabde652e0 base 80871a5bf658

## Blocking

## Polish
- solutions.md:75 (L2-07): the Kaava ends in $v = c\sin\alpha_\text{r} : n_2$, but the Sijoitus goes through $n$ (carried).
- solutions.md:183 (L3, acceptance angle): $n_0 = 1{,}00$ is dropped silently (carried).

## Checked
- Added fy7-12-L2-10: $v = c : n$ and $t = nL : c$, as the lesson teaches. The task states the axial-ray assumption that the lesson's formula needs (no zigzag).
- Recomputed: $t = 4{,}90\cdot10^{-4}\,\text{s}$, giving $10^{-3}\,\text{s}$ (both conventions). R2: $n = 1{,}45\ldots1{,}50$ gives $4{,}83\ldots5{,}00\cdot10^{-4}\,\text{s}$, the same decade. R1: the mantissa 4,9 is outside 2,5…3,5.
- Distractors: L in m gives $4{,}9\cdot10^{-7}$, so $10^{-6}$. $L/(nc)$ gives $2{,}3\cdot10^{-4}$, so $10^{-4}$. $3{,}00\cdot10^{5}$ with metres gives $0{,}49\,\text{s}$, so $10^{0}$. The feedback is right, and exactly one option is correct.
- Reasons: $L/c = 3{,}3\cdot10^{-4}\,\text{s}$ (a factor of 1,47 short) is right. $nc = 4{,}4\cdot10^{8}\,\text{m/s} > c$ is right. Exactly one correct reason.
- The vacuum comparison ($3{,}3\cdot10^{-4}\,\text{s}$, ratio $n$) is a real check.
- answers.py asserts run and pass. The hash was the same at the start and the end.
