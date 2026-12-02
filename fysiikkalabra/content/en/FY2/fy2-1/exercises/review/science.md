VERDICT: FAIL
CONTENT-HASH: 953a853271e7eace

## Blocking
- content/en/FY2/fy2-1/exercises/solutions.md:281 (L3-04 Principle, third paragraph) — A: "Energy is conserved, so when fossil energy is replaced with hydro and wind power, the energy needed for the same use does not change, only its source does." This is the old wording that the audit rejected: it derives the constant demand from energy conservation. It now contradicts the fixed answer to c) a few lines below ("The law of conservation of energy does not explain why the total consumption stays the same: that is an assumption of the task"). The Finnish version has already been corrected. — Translate the Finnish Periaate: "In part c the total consumption is assumed to stay the same. Energy is conserved, so the fossil energy that is replaced must come from some other source."

## Polish
- solutions.md L3-04 c) last paragraph: "at least $70\,\text{PJ}$ more than now, that is more than $190\,\text{PJ}$" mixes "at least" and "more than", and part c) itself says "more than $70\,\text{PJ}$". Use "more than" in both places (the same issue as in fi).
- solutions.md L3-01 Reasonableness: the Finnish clause "and the increase is smaller than the decrease in potential energy because of friction" is missing. Add it for parity.
- solutions.md L3-01 and L3-02 Principle: "The system is isolated" is stated, but the task never names the system. Name it in the solution, e.g. "the sledge, the child, the hill and the air" (C).

## Checked
- Hash 953a853271e7eace at the start and at the end.
- Previous Blocking fixed: no $E_\text{alussa}$/$E_\text{lopussa}$ is left in the English solutions.
- Parity with fi, checked by a script: all ids are the same, and answer, unit and tolerance are identical for every numeric task (only the text answers of L1-04, L1-06–L1-09 and L3-03 differ, as translations). The numbers in each task text and the L3-04 data rows are identical. The multisets of numbers in the L3-01, L3-02 and L3-04 solutions are identical to fi.
- L3-01: my own model gives $E_\text{k,B} = 2400 - 1200 - (2400 - 1800)/2 = 900\,\text{J}$, which matches json and answers.py. The task states the equal-loss assumption.
- L3-02: $5.00 \cdot 0.8^5 = 1.638\,\text{J}$ after the fifth bounce, and $E_\text{thermal} = 3.36\,\text{J}$. The English Principle ("multiplied by $0.80$") is correct, unlike the fi wording.
- L3-04 c): more than 70 PJ, and hydro and wind more than 190 PJ. Recomputed. The c) answer paragraph is correct.
