VERDICT: PASS
CONTENT-HASH: f7c887067ef7229c
SCOPE: delta added-exercise from 5c5e2726a63ff9d8 base 7c23a78e2fbb

## Blocking

## Polish
- content/fi/FY4/fy4-9/exercises/solutions.md (L2-10 Järkevyys) and the last reason's feedback — "voima on vain $620\,\text{N}$" is the net force, less than the weight $687\,\text{N}$. The floor pushes with about $1{,}3\,\text{kN}$. Write "kokonaisvoima" there so it cannot be read as the floor's force.

## Checked
- Round 1 blocker fixed: the $10^{3}$ option now stands for $\Delta t$ read as $0{,}5\,\text{s}$, which gives $620\,\text{N}$ (mantissa $6{,}2$, decade 3, unambiguous). answers.py asserts it.
- Recomputed: $v = \sqrt{2gh} = 4{,}43\,\text{m/s}$, $p = 310\,\text{kg·m/s}$ and $F = 6{,}20\cdot10^{3}\,\text{N}$, so $10^{4}\,\text{N}$. The extremes $4{,}62\ldots8{,}49\cdot10^{3}\,\text{N}$ stay in the same decade.
- The other options: $5\,\text{s}$ gives $62\,\text{N}$ ($10^{2}$) and $5\,\text{ms}$ gives $6{,}2\cdot10^{4}\,\text{N}$ ($10^{5}$). Exactly one option is correct.
- Reasons: exactly one is correct. The numbers $a = 88{,}6\,\text{m/s}^2$ and $F/mg \approx 9$ are right, as is the unit argument against $mv$ as a force.
- The task asks for the net force, so $F = \Delta p/\Delta t$ applies. The solution states its assumptions.
- answers.py runs, and its asserts hold.
- Hash f7c887067ef7229c at start and end.
