VERDICT: PASS
CONTENT-HASH: b41b4699c462d600

Full review, round 2 (en). The hash was b41b4699c462d600 at the start and at the end.

## Blocking

## Polish
1. Chart `kartta`: the work row "$W = p\Delta V$" (work done by the gas) sits next to "$\Delta U = Q + W$" (work done on the gas). The text separates the two with $W_\text{k}$. Consider writing $W_\text{k} = p\Delta V$ on the work row.
2. s6 a model diagram: $\overline{F}_\text{p}$ starts on the upper face at the pad and points up, so it reads as a pull. The text, part b and the "Suction pulls" mistake all describe it as a push from the outside air. Consider drawing it from the lower face.
3. s5 b: "$30\,{}^\circ\text{C}$ → about $27\,\text{g/mol}$" holds only when the air is assumed to be at room temperature before pumping and at $30\,{}^\circ\text{C}$ after (two-state calculation: $26.6$). The one-state form gives $26.2$. Consider accepting $26$–$27$ in the rubric.

## Checked
- **Round-1 blocker fixed.** The label in figure `kone` is now $W_\text{k} = 350\,\text{J}$. No $W_\text{g}$ is left in any unit text. The figure's numbers add up ($1000 = 350 + 650$) and match its aria-label, the derivation and the inquiry.
- **Numbers recomputed with my own script** (79 values, compared side by side with the stated ones). Unit and inquiry:
  - tyre $286$/$185\,\text{kPa}$; the `rengas` bars are to scale ($1\,\text{px/kPa}$)
  - lt-4 $1.07$; aineisto $0.0602\,\text{mol}$ and all four mistake values
  - Celsius task $114\,\text{kPa}$; tyo $750\,\text{J}$
  - hatch $17.7\,\text{kN}$ and its three mistakes; pump $151.5\,\text{kPa}$ and its three mistakes
  - balloon $832\,\text{kg}$ and its four mistakes; manta $750\,\text{J}$
  - tarkistus-2 $58.3\,\text{kW}$ and its mistakes; well $10.3\,\text{m}$; exit ticket $321\,\text{kPa}$; teacher's $34\,\text{ml}$
- **Sovella s1–s9:** every answer and every intermediate value agrees with answers.py and with my own formulas.
  - s3: I found the extreme lines by brute force over every bar ($-294.4$, $-264.5\,{}^\circ\text{C}$). The least-squares line gives $-279\,{}^\circ\text{C}$.
  - s9: $Q = 2.60\,\text{kJ}$ is consistent with a diatomic ideal gas ($nC_p\Delta T \approx 2.63\,\text{kJ}$).
  - s4 b and s7 d: the temperature-ratio limits ($8\,\%$, about $50\,\%$) are correct.
- **Physics and conditions.** Sign conventions agree everywhere: MAFY's $\Delta U = Q + W$ with $W = -W_\text{k}$, and the tasks use $\Delta U = Q - W_\text{k}$. The ideal-gas validity condition is stated. Extrapolation to absolute zero is presented as a model prediction. The heat-engine, heat-pump and coefficient-of-performance claims follow the guardrails, and no energy "turns into heat".
- **Assessment.** Every choice item has exactly one correct option, and each distractor's feedback is right. Rubric points add up for every part. The s6 b force diagram (weight, $F_\text{p}$, $N$, static friction; equations from the diagram) is correct.
- **Scope.** Everything is FY3 content, plus FY1/FY4 for the cross-module parts.

## Scores

Definitions 5 · Models and conditions 5 · Causality 5 · Quantitative 5 · Simplifications 5 · Consistency 5 · Assessment 5
