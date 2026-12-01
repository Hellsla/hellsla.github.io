VERDICT: FAIL
CONTENT-HASH: 756ea700a7be168e

## Blocking
- content/en/FY2/fy2-7/exercises/solutions.md:250 (L2-05 Explanation) — A, causality. The rewrite turned "the loss decreases much less than the energy fed in, because the pipes are hot …" into "… but the energy fed in decreases by about 48 %, because the pipes are hot and the ground is cold …". The reason now follows the clause about the energy fed in, so it reads as if the energy fed in falls because the pipes are hot. The comparison it is meant to explain (the loss falls less) is no longer stated, and the sentence has two "but". — Fix: "The need for heat decreases in spring: the energy fed in decreases ($820 \to 430\,\text{MWh}$) by about $48\,\%$, but the loss ($75 \to 49\,\text{MWh}$) only by about $35\,\%$. The loss decreases less because the pipes are hot and the ground is cold in spring too, so the loss is a greater share of a smaller energy."

## Polish

## Checked
- Hash 756ea700a7be168e at the start and at the end. The diff touches exercises.json (L2-06, L2-10, L3-04), solutions.md (L2-05, L2-06, L3-04, L2-10) and an answers.py comment.
- Recomputed: 26/75 = 34,7 % ≈ 35 %; 390/820 = 47,6 % ≈ 48 %; ΔP = 262 MW; 262 − 210 = 52 MW = 0,45 % of the consumption; 262/11 341 = 2,3 %; E = 11,603 GWh ≈ 11,6; wind 0,491; nuclear 0,229. All of them agree.
- answers.py: L2-10 11,603 (box 11.6 GWh, tol 0.02), L2-06 0.0625 MW, L3-04 6.593 MWh (box 6.6). No answer, unit or tolerance changed.
- L2-06: the table values are exactly ∝ 1/U² (16, 4.0, 1.0, 0.25 MW). "Idealised model values" states the condition truthfully: the same line and the same transmitted power.
- L3-04: the stated assumption (the loss stays at 9.0 % of the energy sent) is the one the computation 6.0/0.910 = 6.59 MWh needs. The caveat about real pipe losses is correct physics.
- L2-10: the parts were relettered a–c consistently in the task, Find, Formula, substitution and answers.py. No leftover part d.
