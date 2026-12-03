VERDICT: PASS
CONTENT-HASH: 123879023b4243ab

## Blocking

None.

## Polish

1. inquiry `pallo`, Vastaus (carried over, unchanged): the reason given for two significant figures does not hold up. ±1 K in $T_1$ changes $\Delta m$ by only about 1,5 %. The two figures really come from $V = 2800\,\text{m}^3$ and $p = 100\,\text{kPa}$. The answer and the tolerance are right. The fi text says the same.
2. s8 b, rubric `calculation` detail: the shortened form $T_0 = 200\,\text{K} - 200\,\text{K}$ no longer shows where the second 200 K comes from. This is acceptable, because the `equation` criterion just above it gives $T_0 = T_1 - p_1/k$ and the solution shows the step $p_1/k = 200\,\text{K}$. Not an error.

## Checked

- Delta since my last PASS (19e907d9a132dd24, commit 166be0d2a2): only commit 339950e174 changes the fi-easy unit, and it touches only `sovella/solutions.md` (s8 b, s9) and `sovella/tasks.json` (the s8 b rubric detail). No other file in the unit or in `lessons/units/fy9-kaasut` changed.
- s8 b, solution: the row $T_0 = 200\,\text{K} - \dfrac{50\,\text{kPa}}{0{,}25\,\text{kPa/K}}$ is now two rows, $p_1/k = 200\,\text{K}$ and then $T_0 = 200\,\text{K} - 200\,\text{K} = 0\,\text{K}$. This follows the stated formula $T_0 = T_1 - p_1/k$ in order. In the Vastaus, gas B is $k = 0{,}15\,\text{kPa/K}$, so $T_0 = 200\,\text{K} - 200\,\text{K} = 0\,\text{K}$. I recomputed it: $30/0{,}15 = 200$ ✓. Then $\theta_0 = -273{,}15\,{}^\circ\text{C}$, which matches the task's answer value −273,15 (tolerance 0,03).
- s8 b, rubric: the `calculation` detail is the same result (0 K, −273 °C). The rubric is still complete together with `graph_read` ($k$) and `equation` ($T_0 = T_1 - p_1/k$). The points are unchanged.
- s9 a: the $W_\text{k}$ row is now split. $250\,000\,\text{Pa} \cdot 3{,}0 \cdot 10^{-3}\,\text{m}^3 = 750\,\text{J}$ and $\Delta U = 2600 - 750 = 1850\,\text{J}$, recomputed ✓.
- Equal to fi: the fi commit makes the same three changes (the same LaTeX rows and the same rubric detail). The only wording difference is "silloin" in fi-easy where fi has "jolloin", which is a language choice. The physics, the numbers and the points are identical.
- Everything else is unchanged from my round-2 full review, which recomputed all the answers.
- The hash is the same at the start and the end (123879023b4243ab).

## Scores

Definitions 5 · Models and conditions 5 · Causality 5 · Quantitative 5 · Simplifications 5 · Consistency 5 · Assessment 5
