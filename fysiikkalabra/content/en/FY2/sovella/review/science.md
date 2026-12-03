VERDICT: PASS
CONTENT-HASH: c445c48d4308dd13

## Blocking

## Polish
- [Minor] fy2-s1 a) The Formula block ends in $N = E/(kP_\text{n}t)$, but Substitution computes $E_1$ first. This is form only; the numbers are right. Carried from the previous report.
- [Minor] fy2-s1 b) Formula: $E$ is the general energy in $E = Pt$ and the city's consumption in the last row. It is not wrong (category 6). Carried.

## Checked
- Round 1 of the corrected set, full packet. The changes are the merged part a) (number of turbines, then emissions and cuts, 4 p) and the new s2 e) (household emission with each source's figure).
- I recomputed every number with my own formulas:
  - $14.016\,\text{GWh}$, $27.1 \to 28$ ($378\,\text{GWh}$ with 27), and $43.8\,\text{GWh}$, which leads to 9;
  - $3.116 \cdot 10^5$, $1.862 \cdot 10^5$ and $4.18 \cdot 10^3\,\text{t}$; $40.2\,\%$ and $98.7\,\%$;
  - $58.1$, $54.5$, $7$ and $73\,\text{MW}$; $9.636\,\text{GWh}$ and $7.1\,\text{MW}$;
  - the mix: $252.3 + 87.6 + 40.1\,\text{GWh}$, $k = 0.114$, $14\,103\,\text{t}$, $95\,\%$, $64.5$ and $15.5\,\text{MW}$;
  - the alternatives: $473\,\text{GWh}$, $0.54$, $8.7 \cdot 10^4\,\text{t}$, $72\,\%$;
  - s2 e): $33$, $0$ and $2460\,\text{kg}$, $1.3\,\%$, $21\text{–}168\,\text{kg}$.

  All agree with answers.py.
- A script compared every number in en's tasks.json and solutions.md with fi. The two sets are identical.
- The physics of the merged a) and s2 e) matches the Finnish version:
  - the emission comes from life-cycle factors;
  - the energy cancels in the relative cut;
  - "emission-free during operation, not over its lifecycle";
  - the difference between the sources is compared with the source's own range.
- The tolerances accept the rounded answers.
- Points: 4+4+3+5 = 16 and 3+2+4+4+3 = 16. The criteria add up per part and ask only what the tasks give.
- The hash was the same at the start and at the end.
