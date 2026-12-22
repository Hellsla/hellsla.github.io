VERDICT: PASS
CONTENT-HASH: 7cbc01dd977a99b2

## Blocking

## Polish

## Checked
- Scope of this round: the diff only (solutions.md:244, L3-04 c, $5{,}8\,\%$ changed to $5{,}7\,\%$) and the figure approvals.
- L3-04 c recomputed with my own film formula ($r_1 = -0{,}190$, $r_2 = +0{,}050$, all reflections in the film included): the maximum at $529{,}2\,\text{nm}$, $d = 450\,\text{nm}$ is $5{,}67\,\%$, so $5{,}7\,\%$ is right. The old $5{,}8\,\%$ is the two-beam estimate $(0{,}190 + 0{,}050)^2 = 5{,}77\,\%$.
- The same model gives $2{,}01\,\%$ for $d \to 0$, equal to bare water, so $2{,}0\,\%$ in the same sentence is right and both numbers now come from one model.
- The text around it still agrees: the ratio $5{,}67 : 2{,}01 = 2{,}8$ is "lähes kolminkertaisesti", and the amplitudes $0{,}19$ and $0{,}05$ are right.
- The value $5{,}8\,\%$ is not left anywhere in exercises.json, solutions.md or answers.py.
- L3-04 b is untouched and right: $2nd' = 2\lambda$ gives $360\,\text{nm}$; answers.py runs and gives the same.
- Figures pick-both, pick-low, pick-up, pick-none (code read, not the captures): for air–film–air only the upper reflection inverts, so exactly one option (pick-up) is correct; the descriptions give no verdict.
- The earlier Polish item (L3-05, the unnamed $n$ of air) is settled: the principle states $n = 1{,}00$ (solutions.md:252).
- The hash was the same at the start and the end.
