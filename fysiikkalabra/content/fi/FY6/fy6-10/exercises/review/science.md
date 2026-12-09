VERDICT: FAIL
CONTENT-HASH: c7f4bb8438a9a884

## Blocking
- exercises.json:336 — **A**. The feedback of choice $10^{-11}\,\text{N}$ explains $r = 5{,}3\cdot10^{-9}\,\text{m}$ as "(nanometrit pikometrien sijaan)". Nanometres instead of picometres is a factor of 1000 ($53\,\text{pm} \to 53\,\text{nm} = 5{,}3\cdot10^{-8}\,\text{m}$, giving $F = 8{,}2\cdot10^{-14}\,\text{N}$, decade −13). It is not the factor 100 that the feedback itself states. Nanometres and picometres also appear nowhere in the task. — Fix: delete the parenthesis, or name the slip that gives the factor 100: "(eksponentti $-9$ eikä $-11$)".

## Polish
- exercises.json (L2-11 task text) — "noin $0{,}53\cdot10^{-10}\,\text{m}$ (annettuna $5{,}3\cdot10^{-11}\,\text{m}$)" gives the same number twice. One form is enough. This is style.

## Checked
- Delta only: fy6-10-L2-11 (choices, reasons, solution, answers.py lines).
- Law: Coulomb $F = k\,\lvert q_1q_2\rvert : r^2$, the brief's form, with $q = \pm e$. MAFY $k = 8{,}988\cdot10^{9}$ and $e = 1{,}602\cdot10^{-19}\,\text{C}$. The point-charge, classical-orbit picture is a fair simplification (C).
- I recomputed it: $F = 8{,}21\cdot10^{-8}\,\text{N}$, decade −7. R1: the mantissa 8,2. R2: $r = 0{,}50\ldots0{,}60\cdot10^{-10}\,\text{m}$ gives $9{,}2$ and $6{,}4\cdot10^{-8}\,\text{N}$, both $10^{-7}$.
- Wrong choices: $r = 5{,}3\cdot10^{-10}$ gives $8{,}2\cdot10^{-10}$ (−9; factor $10^{2}$ right). $5{,}3\cdot10^{-13}\,\text{m}$ (the value read as cm) gives $8{,}2\cdot10^{-4}$ (−3). $5{,}3\cdot10^{-9}$ gives $8{,}2\cdot10^{-12}$ (−11; the "$10^{4}$" is right, the nm/pm label is not).
- Reasons: no square gives $4{,}4\cdot10^{-18}\,\text{N}$. Gravity $Gm_\text{e}m_\text{p}:r^2 = 3{,}6\cdot10^{-47}\,\text{N}$, ratio $2{,}3\cdot10^{39}$ ("noin $10^{39}$"). 1 C each gives $3{,}2\cdot10^{30}\,\text{N}$. All are right, and exactly one reason is correct.
- Reasonableness check: $a = F : m_\text{e} = 9{,}0\cdot10^{22}\,\text{m/s}^2$, which is right.
- Hash read at the start and at the end: the same.
