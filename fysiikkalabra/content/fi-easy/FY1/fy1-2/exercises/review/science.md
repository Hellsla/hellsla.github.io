VERDICT: FAIL
CONTENT-HASH: 320485a87dd1b6f6

## Blocking
- content/fi-easy/FY1/fy1-2/exercises/exercises.json:354 (fy1-2-L2-09, fourth reason) — A: $9{,}6\cdot10^{8}\,\text{m}$ is not "yli kolmannes matkasta Kuuhun": the Moon is $3{,}84\cdot10^{8}\,\text{m}$ away, so it is about $2{,}5$ times the distance to the Moon. — Write "noin kaksi ja puoli kertaa matka Kuuhun".

## Polish
- exercises.json:354 — the product $c\cdot3{,}2$ has the unit m/s, not m; the feedback could say that the unit already shows the error (as the first reason's feedback does) instead of quoting a length.

## Checked
- Recomputed in one script: $s = c/f = 2{,}998\cdot10^{8}\,\text{m/s} / 3{,}2\cdot10^{9}\,\text{1/s} = 0{,}0937\,\text{m}$, mantissa 9,37 → $10^{-1}\,\text{m}$ (R1 holds).
- R2: $f = 2{,}5\ldots4{,}0\,\text{GHz}$ gives $0{,}075\ldots0{,}120\,\text{m}$, all $10^{-1}$; the range is realistic for desktop processors.
- Distractors each come from a named error and the numbers are right: km instead of m → $9{,}4\cdot10^{-5}$ ($10^{-4}$); giga as $10^{10}$ → $9{,}4\cdot10^{-3}\,\text{m}$ ($10^{-2}$); giga as $10^{8}$ → $0{,}94\,\text{m}$ ($10^{0}$).
- Reasons: exactly one correct; $cf$ gives m/s² and $9{,}6\cdot10^{17}$ (right); "ei edes millimetriä" refuted with $94\,\text{mm}$ (right).
- Physics: "korkeintaan valon nopeudella" is a correct upper bound; $t = 1/f$, $s = ct$ from the lesson, solved symbolically before substitution.
- Diff in solutions.md:84 (L1 solution, `= 3,2·10⁹ Hz` removed) leaves a correct conversion.
- answers.py assertion matches; hash the same at start and end.
