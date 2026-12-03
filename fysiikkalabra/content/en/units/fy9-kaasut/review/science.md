VERDICT: PASS
CONTENT-HASH: d738a2b640ce4999

Delta-in-full review, round 3 (en). The hash was d738a2b640ce4999 at the start and at the end. The diff since my round-2 PASS (b41b4699c462d600, commit 286318f078 to HEAD) touches only `sovella/solutions.md` (s8 b, s9 a) and `sovella/tasks.json` (the s8 b rubric `calculation` detail). answers.py, figures.py, unit.md and inquiry.json are unchanged.

## Blocking

## Polish
1. s8 b answer, gas B: "$k = 0.15\,\text{kPa/K}$, so that $T_0 = 200\,\text{K} - 200\,\text{K}$" leaves out the step $p_1/k = 30\,\text{kPa} / (0.15\,\text{kPa/K}) = 200\,\text{K}$. That step is shown for gas A just above. Consider adding "$p_1/k = 200\,\text{K}$" for B.
2. Round-2 polish items 1–3 (the `kartta` work row, the direction of the s6 $\overline{F}_\text{p}$ arrow, the s5 b accepted range) are not part of this diff and still stand as suggestions.

## Checked
- **s8 b substitution.** The new rows are $k = 50\,\text{kPa}/200\,\text{K} = 0.25\,\text{kPa/K}$; $p_1/k = 50\,\text{kPa}/(0.25\,\text{kPa/K}) = 200\,\text{K}$; $T_0 = 200\,\text{K} - 200\,\text{K} = 0\,\text{K}$; $\theta_0 = -273.15\,{}^\circ\text{C}$. I recomputed each one. They follow the stated formula $T_0 = T_1 - p_1/k$ step by step, so the solution is symbolic first and complete. Units are consistent (kPa ÷ kPa/K = K). Two rows share one source line separated by `\\`, which is still a valid `aligned` row break.
- **s8 b, gas B.** $30/0.15 = 200\,\text{K}$, so $T_0 = 0\,\text{K}$. The result is correct, and the claim that the slope depends on $n$ while the intercept does not is unchanged and correct.
- **s8 b rubric.** The `calculation` detail "$T_0 = 200\,\text{K} - 200\,\text{K} = 0\,\text{K}$, that is, $\theta_0 = -273\,{}^\circ\text{C}$" matches the solution. The equation $T_0 = T_1 - p_1/k$ stays in the `equation` criterion, and the slope stays in `graph_read`, so the shortened detail drops no assessed step. Points are unchanged (4 criteria, 1 each). The numeric answer $-273.15\,{}^\circ\text{C}$ ± 0.03 is unchanged.
- **s9 a.** The split row is $W_\text{k} = 250\,000\,\text{Pa} \cdot 3.0 \cdot 10^{-3}\,\text{m}^3 = 750\,\text{J}$, and then $\Delta U = 2600\,\text{J} - 750\,\text{J} = 1850\,\text{J}$. I recomputed both. The sign convention $\Delta U = Q - W_\text{k}$ is unchanged.
- **Consistency.** The values agree with answers.py (s8-b-kA 0.25, s8-b-kB 0.15, T0A/T0B 0.0, s8-b −273.15; s9-a-W 750, s9-a 1850).

## Scores

Definitions 5 · Models and conditions 5 · Causality 5 · Quantitative 5 · Simplifications 5 · Consistency 5 · Assessment 5
