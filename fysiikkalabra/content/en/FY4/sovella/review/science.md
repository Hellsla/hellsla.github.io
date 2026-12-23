VERDICT: PASS
CONTENT-HASH: 2627c5712205b3ca

## Blocking

## Polish
Carried over (text unchanged):
- solutions.md fy4-s3 d, Principle — "changes only when a force acts on it (Newton's first law)" — "only when the net force on it is not zero".
- solutions.md fy4-s3 c, Reasonableness — "typical for a rear-end collision" and "the body can withstand it" have no basis in the task or a source — leave the two claims out.
- solutions.md fy4-s2 c, Formula — start from the energy principle with $W = -F_\text{res}s$, as in part b.

## Checked
- Delta since 5df19228de: only the intro sentence of tasks.json changed; it now gives $g = 9.81\,\text{m/s}^2$ for the acceleration of free fall. Solutions, rubrics, answers.py and figures.py are unchanged; the rest stands on the previous PASS.
- The value, unit and name are right, and the sentence says the same as the Finnish intro. Every $g$ in solutions.md is $9.81\,\text{m/s}^2$; no other value occurs.
- Recomputed from the task data with this $g$: $\mu_\text{A} = 0.0301$, $\mu_\text{B} = 0.0449$, $a_0 = 0.449\,\text{m/s}^2$ and $\mu = 0.0241$; $17.16\,\text{m/s}$, $29.08\,\text{N}$, $13.57\,\text{m/s}$; $7.86\,\text{m/s}$, $13.64\,\text{m/s} = 49.1\,\text{km/h}$. All agree with answers.py and lie inside the tolerances.
- The sentence gives a constant only: it names no model and adds nothing outside FY4.
- Captures: none opened.
