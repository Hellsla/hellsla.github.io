VERDICT: FAIL
CONTENT-HASH: b08062fe54f43a87

Full review, round 1 (en). The hash changed three times mid-review because another session was editing (W_g → W_k in the inquiry, solutions and tasks; the s7 d `\t` escape; lt-6 and s7 d $W$ → $W_\text{k}$). This report judges b08062fe54f43a87.

## Blocking
1. **A, consistency (unit.md, figure `kone`).** The label is `$W_\text{g} = 350\,\text{J}$`, but the text defines only $W_\text{k}$. The aria-label, the derivation, inquiry.json, solutions.md and tasks.json all use $W_\text{k}$, so one quantity has two symbols and one of them is undefined. Fix: `$W_\text{k} = 350\,\text{J}$`.

## Polish
1. Chart `kartta`: "$W = p\Delta V$" (work done by the gas) sits next to "$\Delta U = Q + W$" (work done on the gas). Consider $W_\text{k} = p\Delta V$ on the work row.
2. s6 a diagram: $\overline{F}_\text{p}$ starts on the upper face at the pad and reads as a pull. Part b and the "Suction pulls" mistake show it as a push; draw it as a push on the lower face.
3. s5 b: "$30\,{}^\circ\text{C}$ → about $27\,\text{g/mol}$" holds only with the two-state calculation ($26.6$). The simple form gives $26.2$. Accept $26$–$27$.

## Checked
- Every number recomputed with my own script. Unit and inquiry: tyre $185\,\text{kPa}$, aineisto $0.0602\,\text{mol}$, hatch $17.7\,\text{kN}$, pump $151.5\,\text{kPa}$, balloon $832\,\text{kg}$, $750\,\text{J}$, $58.3\,\text{kW}$, well $10.3\,\text{m}$, every mistake value.
- Sovella s1–s9 match answers.py. That includes the s3 extreme lines, which I found by brute force ($-294.4$, $-264.5$). s9 is consistent with a diatomic $C_V$.
- Rubric points add up. Every choice has exactly one correct option, and each distractor's feedback is right. The sign conventions agree. Heat-engine and heat-pump claims follow the guardrails.
- The kone arrows are to scale. The FY3 task figures match their data. The s6 b force diagram is right.
- The hash was the same at the end.

## Scores

Definitions 5 · Models and conditions 5 · Causality 5 · Quantitative 5 · Simplifications 5 · Consistency 3 · Assessment 5
