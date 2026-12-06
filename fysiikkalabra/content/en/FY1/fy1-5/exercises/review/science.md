VERDICT: FAIL
CONTENT-HASH: eb884e16c2ccb082

## Blocking
- exercises.json:279 (fy1-5-L2-09, option $10^{7}\,\text{s}$) — A: "a speed of only about $0.03\,\text{km/h}$" is wrong. $36\cdot3600\cdot60\,\text{s} = 7.8\cdot10^{6}\,\text{s} = 2160\,\text{h}$, and 180 km / 2160 h = $0.083\,\text{km/h}$ (with exactly $10^{7}$ s it is 0.065 km/h). fi and fi-easy :279 have the same "0{,}03". — Write "about $0.08\,\text{km/h}$ (about 2 cm/s)".
- exercises.json:299 (reason 4 feedback) — A: "This reasoning leads to the option $10^{4}\,\text{s}$: $t = 3.6\cdot10^{4}\,\text{s}$." The mantissa 3.6 is above 3, so by the course's rule (glossary *suuruusluokka*, used in this task's own solution) $3.6\cdot10^{4}$ rounds to $10^{5}$, the correct option. The feedback contradicts the rule. fi and fi-easy :299 have the same text. — For example: "This gives $t = 3.6\cdot10^{4}\,\text{s} = 10\,\text{h}$, under a third of the real time. It happens to round to $10^{5}$, but the reasoning is wrong."

## Polish
- solutions.md:248 — "walking hundreds of kilometres": the distance is 180 km. This was round 1 polish and is still open. — "nearly two hundred kilometres".

## Checked
- The round 1 blocking item is fixed. The $10^{7}$ option now names "3600 and then 60 again": $36\cdot3600\cdot60 = 7.8\cdot10^{6}$, so $10^{7}$. Right.
- The round 1 polish is fixed: 18 km/h is now "ordinary cycling", and "snail" is gone.
- Recomputed: $t = 180/5\,\text{h} = 36\,\text{h} = 1.30\cdot10^{5}\,\text{s}$, so $10^{5}$. This is the one correct option. R1 holds (1.3). R2: at 4…6 km/h, 1.08…1.62·10⁵ s are all $10^{5}$. answers.py runs.
- Option $10^{3}$: 1000 s ≈ 17 min, 648 km/h, and 36·60 = 2160 gives $10^{3}$. Right.
- Option $10^{4}$: 50 km/h gives 3.6 h = 1.3·10⁴ s. Right.
- Reasons 1–3: km²/h and hours, not seconds, are right. Exactly one reason is correct.
- The m/s and km LaTeX wrapping (L1-08, L1-09) changes no physics.
- Hash with --exercises --lang en at the start and the end: eb884e16c2ccb082.
