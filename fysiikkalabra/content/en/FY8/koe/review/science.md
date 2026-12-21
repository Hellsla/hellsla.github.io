VERDICT: FAIL
CONTENT-HASH: 109210fcf47e49c1

## Blocking
- **A. solutions.md, fy8-k6 d, Formula, row 4.** The row is inverted. From row 3, $\dot{H} = \dfrac{\dot{H}_0}{9} e^{-\mu d}$, it follows that $e^{-\mu d} = \dfrac{\dot{H}}{\dot{H}_0/9}$ ($0.5 : 17.8 \approx 0.028$). The printed right side is $35.6$, but $e^{-\mu d}$ cannot exceed $1$; taken literally it gives a negative $d$. Row 5 and the result $31\,\text{mm}$ are right.
  - Fix: replace `e^{-\mu d} &= \dfrac{\dot{H}_0 / 9}{\dot{H}}` with `e^{\mu d} &= \dfrac{\dot{H}_0 / 9}{\dot{H}}` (delete the minus sign). Row 5 then follows directly by taking the logarithm.
  - The Finnish original (solutions.md line 512) and the fi-easy version (line 522) have the same error and need the same fix.

## Polish
- fy8-k5 b, Answer: "absorbs photons only when the energy of the photon is at least $10.2\,\text{eV}$" is not an error. It states a necessary condition, which is true, and the Principle and the rubric say that the energy must match a level difference exactly. It can still be misread as "every photon above $10.2\,\text{eV}$ is absorbed". Suggested first sentence: "The smallest photon energy that hydrogen in the ground state can absorb is $10.2\,\text{eV}$ (the transition $1 \to 2$)." The Finnish and fi-easy sentences are the same.
- figures.json, alt text of fy8-k3-graph: "the calculated number of decays" should be "the number of pulses counted". The values are measured counts, and a counter registers only a part of the decays.

## Checked
- The hash was 109210fcf47e49c1 at the start and at the end.
- One script with my own formulas recomputed the numerical results of k1–k7 from the task data. All agree with the solutions and answers.py, including the k2 extreme lines (slope scan: $h$ from $6.18$ to $7.37 \cdot 10^{-34}\,\text{J}\,\text{s}$), the k3 and k6 fits, and the k7 carbon-11 values.
- Finnish against English: a script compared structure, keys, points, correct options, answers, tolerances and every number in tasks.json and solutions.md. There are no real differences; the flagged lines differ only in word order or Finnish case endings.
- k1: each item has exactly one correct option, and the distractor explanations are right.
- Physics, conditions, scope, units, rubric criteria and accepted methods were judged throughout. Invented data is marked as an example.
- Figures: judged from figures.py and the translated labels and alt texts; the rendered English page was not opened, because no English preview exists.
