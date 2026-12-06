VERDICT: PASS
CONTENT-HASH: deb663a66b8d6c5b

## Blocking

## Polish
- content/fi-easy/FY1/fy1-3/exercises/exercises.json:113, solutions.md:301 and :309 (fy1-3-L1-10) — "litra vettä painaa noin 1 kg" uses the everyday verb for a mass; the task then asks for "massa". C at this level, but "litran vettä massa on noin $1\,\text{kg}$" keeps mass and weight apart before FY2.
- exercises.json:137 (option $10^{4}$) — "ammeen tilavuudeksi oletetaan $10\,\text{m}^3$" states a wrong guess rather than a reasoning error; the earlier wording (litres confused with cubic metres) named the slip. Optional.

## Checked
- Round-1 polish handled: L1-10 now gives "1 litra ≈ 1 kg" in the task and solves with $m = V\cdot1\,\text{kg/l}$ (no $\rho V$ needed); MAFY $998{,}2\,\text{kg/m}^3$ only as a check.
- L1-10 recomputed: $150\,\textsf{l}$ → $150\,\text{kg}$ ($149{,}7\,\text{kg}$ with MAFY), mantissa 1,5 → $10^{2}$; R1 holds; R2: $100\ldots250\,\textsf{l}$ → $99{,}8\ldots249{,}5\,\text{kg}$, all $10^{2}$ (even $300\,\textsf{l}$ stays $10^{2}$); range defensible.
- L1-10 distractors: $10^{0}$ one litre, $10^{1}$ one $10\,\textsf{l}$ bucket (15 buckets = $150\,\textsf{l}$), $10^{4}$ = $10\,\text{m}^3$; consequences computed right; exactly one correct option.
- All 21 numeric answers recomputed in one script and equal answers.py: e.g. L2-01 $4{,}83\,\%$, L2-02 $10{,}67\,\text{mm}$, L2-05 $1{,}820\,\text{s}$, L2-07 $N = 14$, L3-01 $-1{,}71\,\%$, L3-04 $2{,}41\,\text{s}$ ($2{,}48\,\text{s}$ with all eight), L1-09 $1{,}18\,\%$, L3-06 $0{,}00246\,\%$ and $c\,\Delta t = 18\,\text{m}$.
- Tolerances admit the rounded answers the solutions give (L1-03 $0{,}4$, L2-01 $5\,\%$, L3-01 $-2\,\%$).
- Terms follow the guardrails: virhearvio as an estimate of uncertainty, half range not called the mean's uncertainty, outlier dropped only for a recorded cause (L3-04), overlap/non-overlap not proof (L2-08, L3-05).
- L2-05 check: $33\tfrac{1}{3}$ rpm → $1{,}800\,\text{s}$, just outside $1{,}820 \pm 0{,}015\,\text{s}$: stated right.
- L2-08: one correct option; distractors' feedback correct (difference $0{,}06\,\text{s}$ vs $0{,}2\,\text{s}$; ranges $0{,}4$ and $0{,}3\,\text{s}$).
- Solutions symbolic before substitution, notation as in the brief; inside FY1 scope.
- Options and reasons are short and fit 360 px; hash the same at start and end.
