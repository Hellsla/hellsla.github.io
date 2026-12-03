VERDICT: PASS
CONTENT-HASH: 2dfaa2fb9b6cdadc

## Blocking

## Polish
1. s8 b rubric `calculation` detail now reads "$T_0 = 200\,\text{K} - 200\,\text{K}$". A grader cannot see that the second 200 K is $p_1/k$. You could write "$T_0 = 200\,\text{K} - \tfrac{50\,\text{kPa}}{0{,}25\,\text{kPa/K}} = 200\,\text{K} - 200\,\text{K} = 0\,\text{K}$" on two lines, or name it "$\tfrac{p_1}{k} = 200\,\text{K}$".
2. The s8 b Vastaus has the same gap for gas B: "$k = 0{,}15\,\text{kPa/K}$, jolloin $T_0 = 200\,\text{K} - 200\,\text{K}$". Adding "($30\,\text{kPa}/0{,}15\,\text{kPa/K} = 200\,\text{K}$)" would show where the number comes from.
3. Earlier polish items 1–5 (s6 b wording and friction arrow, s2 b criterion, sign of $\Delta V$ in the Kaava section, teacher.md count) are unchanged. They are still optional.

## Checked
- Delta since PASS 5b29f09c540b9f5b: commit 339950e174 changes only solutions.md (s8 b, s9 a) and tasks.json (the s8 b rubric `calculation` detail). No other unit file changed.
- s8 b Sijoitus: the new row $\tfrac{p_1}{k} = \tfrac{50\,\text{kPa}}{0{,}25\,\text{kPa/K}} = 200\,\text{K}$ follows from the stated formula $T_0 = T_1 - \tfrac{p_1}{k}$. The next row gives $T_0 = 0\,\text{K}$ and then $\theta_0 = -273{,}15\,{}^\circ\text{C}$. The steps are symbolic first and none is missing.
- s8 b gas B: $k_\text{B} = 0{,}15\,\text{kPa/K}$, $30/0{,}15 = 200\,\text{K}$, $T_0 = 0\,\text{K}$. These are correct.
- s8 b rubric: the shortened detail still matches the solution. Criterion `equation` still asks for $T_0 = T_1 - p_1/k$. The points are unchanged (4).
- s9 a: the split row $W_\text{k} = 250\,000\,\text{Pa}\cdot 3{,}0\cdot10^{-3}\,\text{m}^3 = 750\,\text{J}$ gives $\Delta U = 2600 - 750 = 1850\,\text{J}$. The `aligned` alignment marks are valid.
- Recomputed independently: $k_\text{A} = 0{,}25$, $T_{0}$ = 0 K for both gases, −273,15 °C; $W_\text{k} = 750\,\text{J}$, $\Delta U = 1850\,\text{J}$, $n = 0{,}1026\,\text{mol}$. All agree with answers.py (s8-b-kA/kB/T0A/T0B, s9-a, s9-a-W).
- The answers, tolerances and every other task are unchanged from the passed version. The round-2 checks still hold.
- Hash 2dfaa2fb9b6cdadc at the start and the end.

## Scores
Physics 5/5 · Numbers 5/5 · Consistency 5/5 · Assessment 5/5
