VERDICT: PASS
CONTENT-HASH: de43697090264b53

## Blocking

## Polish
- solutions.md (L2-05, L2-06, L3-02, L3-03): carried from the previous report. A display block is followed directly by ", missä …", so the comma opens a new line. This is layout, not physics.

## Checked
- The diff changes one sentence in solutions.md (L2-05 Vastaus): "noin $\pm 8\,\%$" became "noin $\pm 9\,\%$". This is the fix the previous report asked for. exercises.json and answers.py are unchanged.
- Recomputed: $\sqrt{72} = 8{,}49$; $8{,}49 / 64 = 13{,}3\,\%$; $\ln(283/64) = 1{,}487$; $13{,}3\,\% / 1{,}487 = 8{,}9\,\% \approx \pm 9\,\%$. The estimate now agrees with the numbers the sentence gives.
- The answer is unchanged: $T_{1/2} = 320\,\text{s} \cdot \ln 2 / \ln(283/64) = 149{,}2\,\text{s}$.
- The hash was de43697090264b53 at the start and at the end.
