VERDICT: PASS
CONTENT-HASH: c0d54568b62232f7

## Blocking

## Polish

## Checked
- Delta: the one changed line (solutions.md:243, fy8-9-L2-05 Vastaus), judged in context with lines 235–245.
- "noin $\pm 9\,\%$" now matches the stated reasoning: $\sqrt{72} = 8{,}49$, $8{,}49/64 = 13{,}3\,\%$, $\ln(283/64) = 1{,}487$, $13{,}3\,\% : 1{,}487 = 8{,}9\,\% \approx 9\,\%$ (recomputed). This resolves my previous Polish item.
- If the scatter of $R_0$ is included as well ($\sqrt{291}/283/1{,}487 \approx 4\,\%$), the combined value is about $10\,\%$. The text bases its rough estimate on the dominant late point only, which is a fair simplification (C).
- $T_{1/2} = 320\,\text{s}\cdot\ln 2/\ln(283/64) = 149{,}2\,\text{s}$ (recomputed), unchanged; the answer, tolerance, task data and answers.py are untouched by the diff.
- Poisson scatter is still taken from the gross count $72$ and compared with the net count $64$, which is correct.
- Hash (`--exercises --lang fi-easy`) `c0d54568b62232f7` at start and end.
