VERDICT: FAIL
CONTENT-HASH: b26cb63dc7dffaff

## Blocking
- content/fi/FY4/fy4-9/exercises/exercises.json:339 (L2-10, option $10^{3}\,\text{N}$ feedback) — assessment correctness: the error this option names ("liikemäärä $p \approx 310$ luetaan voimaksi") gives $310$, mantissa $3{,}1$, $\log_{10} 310 = 2{,}49$. That value lies in the ambiguous $2{,}5\ldots3{,}5$ band R1 excludes, and on a log scale it is nearer $10^{2}$. A student who makes exactly this error can fairly choose $10^{2}\,\text{N}$ and then gets the "$\Delta t = 5\,\text{s}$" diagnosis, which is not their error. — Fix: let the $10^{3}$ option stand for an unambiguous error, e.g. $\Delta t$ read as $0{,}5\,\text{s}$ ($620\,\text{N}$, mantissa $6{,}2$; the knee-bend number the set already uses), and leave "$p$ read as a force" to the reasons list, where reason 2 already handles it. Add that case to the answers.py decade assert.

## Polish
- solutions.md:293 (L2-10 Järkevyys) and the last reason's feedback — "pysähtyminen kestää $0{,}5\,\text{s}$, voima on vain $620\,\text{N}$". This is the net force, smaller than the weight ($687\,\text{N}$). The floor still pushes with $N = F + mg \approx 1{,}3\,\text{kN}$. Add "kokonaisvoima" so no one reads $620\,\text{N}$ as the floor's force.

## Checked
- Only L2-10 was added (exercises.json, solutions.md, answers.py lines).
- Recomputed: $v = \sqrt{2gh} = 4{,}43\,\text{m/s}$, $p = 310\,\text{kg·m/s}$ and $F = \Delta p/\Delta t = 6{,}20\cdot10^{3}\,\text{N}$ → $10^{4}\,\text{N}$. R1 holds (mantissa $6{,}2$). R2 holds: the extremes give $4{,}62\cdot10^{3}\ldots8{,}49\cdot10^{3}\,\text{N}$, all $10^{4}$.
- The other wrong options: $\Delta t = 5\,\text{s}$ → $62\,\text{N}$ ($10^{2}$); $\Delta t = 5\,\text{ms}$ → $6{,}2\cdot10^{4}\,\text{N}$ ($10^{5}$). These are right and clear of the boundary.
- The physics is right: the task asks for the mean *net* force, and the impulse principle gives it. $a = 88{,}6\,\text{m/s}^2$ and $F/mg = 9{,}0$ are right. The reasons have exactly one correct, and the $mv$-as-force and $mg$ reasons' feedbacks are right.
- The solution states its assumptions (constant mean force, net = floor's force + weight), the symbols first, the estimate and a range check.
- Hash b26cb63dc7dffaff at start and end.
