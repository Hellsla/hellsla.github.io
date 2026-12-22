VERDICT: PASS
CONTENT-HASH: 06f9a2c2f9c5f7dc
SCOPE: delta added-exercise from 7165b6789e1e247e base 7c23a78e2fbb

## Blocking

## Polish
- solutions.md:282 — the head-estimate row "$2{,}6\cdot10^{-38} : 2{,}5\cdot10^{-21}$" can be read either way (a : b · c). The value $9{,}4\cdot10^{-8}$ is right. Brackets or a \frac would remove the ambiguity. This is optional.

## Checked
- Delta only: fy6-10-L2-11 (task, choices, reasons, solution, answers.py lines).
- Previous A fixed: the $10^{-11}$ feedback now names an exponent slip ($-9$ instead of $-11$), with no pm/nm label.
  - $r$ 100 times too large gives $F$ $10^{4}$ times too small: $8{,}21\cdot10^{-12}\,\text{N}$, decade −11.
  - The ratio $10^{4}$ is checked.
- The previous polish is done: the task gives $r$ in one form only.
- Law: Coulomb $F = k\,\lvert q_1q_2\rvert : r^2$, the brief's form. MAFY $k = 8{,}988\cdot10^{9}$, $e = 1{,}602\cdot10^{-19}\,\text{C}$. The point-charge picture is a fair simplification (C).
- Recomputed: $F = 8{,}21\cdot10^{-8}\,\text{N}$, which is $10^{-7}$. R1: the mantissa 8,2. R2: $r = 0{,}50\ldots0{,}60\cdot10^{-10}\,\text{m}$ gives $9{,}23$ and $6{,}41\cdot10^{-8}\,\text{N}$, both $10^{-7}$. answers.py's asserts pass.
- Other wrong choices:
  - $5{,}3\cdot10^{-10}\,\text{m}$ gives $8{,}2\cdot10^{-10}$ (−9), and the factor $10^{2}$ is right.
  - The value read as cm, $5{,}3\cdot10^{-13}\,\text{m}$, gives $8{,}2\cdot10^{-4}$ (−3).
- Reasons:
  - Without the square: $4{,}35\cdot10^{-18}\,\text{N}$.
  - With 1 C each: $3{,}2\cdot10^{30}\,\text{N}$.
  - Gravity is negligible.
  - Exactly one reason is correct.
- The gravity numbers are removed from the feedback and the solution, and what remains is right.
- Järkevyys: $a = F : m_\text{e} = 9{,}0\cdot10^{22}\,\text{m/s}^2$, which is right.
- Hash read at the start and at the end: the same.
