VERDICT: FAIL
CONTENT-HASH: ee4d5013c66598b4

## Blocking
- solutions.md:51ff (fy7-13-L1-10, Kaava symbolein): the Kaava opens with $\Delta y = \dfrac{\lambda L}{d}$, a combined formula the lesson never gives (the lesson teaches $d\sin\theta = k\lambda$ and $\tan\theta = x : L$, and warns that sin ≈ tan holds only at small angles). This breaks the house rule "start from the basic principle and derive", and a level-1 student cannot reproduce the step. Fix: derive it in rows, $d\sin\theta_k = k\lambda$ and $\tan\theta_k = y_k : L$; at a small angle $\sin\theta_k \approx \tan\theta_k$, so $y_k \approx \dfrac{k\lambda L}{d}$ and $\Delta y = y_{k+1} - y_k = \dfrac{\lambda L}{d}$. Alternatively, compute $\Delta y = y_1$ from $\sin\theta_1 = \lambda : d$ and $y_1 = L\tan\theta_1$, as the lesson does.

## Polish
- solutions.md fy7-13-L1-10 Tarkempi lasku and the option feedbacks: "$\Delta y$: $633 \cdot 10^{-9} \cdot 2{,}0 : (2{,}0 \cdot 10^{-4})$" substitutes without units. Write $\Delta y = \dfrac{633\cdot10^{-9}\,\text{m} \cdot 2{,}0\,\text{m}}{2{,}0\cdot10^{-4}\,\text{m}}$.
- solutions.md fy7-13-L1-10: "Kerroin $6{,}3$ on yli $3{,}5$" implies a cut at 3,5. The sister tasks say "yli 3". Use "yli 3".
- exercises.json fy7-13-L1-10, $10^{1}$ feedback: with $\lambda = 633\,\mu\text{m}$, $\lambda > d$, so there would be no first-order maximum at all. One clause would make the feedback physically complete.

## Checked
- Added fy7-13-L1-10: the double slit is in scope (interference of coherent sources is in the lesson summary, and L3-04 already uses a double slit). The Periaate states the small-angle condition, and $\Delta y : L \approx 0{,}003$ confirms it.
- Recomputed: $\Delta y = 6{,}33\cdot10^{-3}\,\text{m}$, giving $10^{-2}\,\text{m}$ (both conventions). R2: $L = 1{,}5\ldots2{,}5\,\text{m}$ gives $4{,}7\ldots7{,}9\,\text{mm}$, the same decade. R1: the mantissa 6,3 is outside 2,5…3,5.
- Distractors: $d$ in m gives $6{,}3\cdot10^{-6}$, so $10^{-5}$. $d = 2{,}0\,\text{mm}$ gives $6{,}3\cdot10^{-4}$, so $10^{-3}$. λ in µm gives $6{,}3\,\text{m}$, so $10^{1}$. The feedback numbers are right, and exactly one option is correct.
- answers.py asserts run and pass. The hash was the same at the start and the end.
