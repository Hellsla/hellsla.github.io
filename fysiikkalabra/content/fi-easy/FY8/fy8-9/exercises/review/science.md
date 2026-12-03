VERDICT: PASS
CONTENT-HASH: 9ffc5cfc50bcfb57

## Blocking

## Polish
- content/fi-easy/FY8/fy8-9/exercises/solutions.md:243 — The text gives the precision as "noin $\pm 8\,\%$", but its own numbers give $13{,}3\,\% : 1{,}49 \approx 8{,}9\,\%$, which is about $9\,\%$. If the scatter of $R_0$ ($\sqrt{291} \approx 17$, about $6\,\%$) is included too, the result is about $10\,\%$. This is not an error: it is a rough estimate and the answer is unchanged. — Write "noin $\pm 9\,\%$".

## Checked
- Delta: I judged both changed lines in solutions.md in context (the L2 background-subtraction task and L3-04's Järkevyys).
- L2 task: the Poisson scatter now comes from the measured count $72$ at $t = 320\,\text{s}$, not from the net count $64$. This is right, because the counting statistics belong to the gross count. The background $8$ is subtracted, which gives the net count $64$ (table line 239).
- I recomputed: $\sqrt{72} = 8{,}49 \approx 8{,}5$, $8{,}5/64 = 13{,}3\,\% \approx 13\,\%$ and $\ln 4{,}42 = 1{,}49 \approx 1{,}5$. These agree with the text.
- I recomputed $T_{1/2} = 320\,\text{s}\cdot\ln 2/\ln(283/64) = 149{,}2\,\text{s}$, which is unchanged.
- L3-04: "pysyy lähes samana" is now accurate. The third pair of points gives $48\,\text{h}\cdot\ln 2/\ln(55{,}9/32{,}8) = 62{,}4\,\text{h}$ (recomputed), and the main result is $64{,}4\,\text{h}$.
- The diff changes no answer, tolerance, task data or answers.py line.
- The hash (`--lang fi-easy`) was `9ffc5cfc50bcfb57` at the start and at the end.
