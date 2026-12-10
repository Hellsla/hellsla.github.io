VERDICT: PASS
CONTENT-HASH: 9080d3dd0bccfe1c
SCOPE: delta added-exercise from 70942c7b519edcb2 base 7c23a78e2fbb

## Blocking

## Polish
- exercises.json:144, solutions.md (L1-10) — "läpilyöntikestävyys": the LOPS content and the FY6 chapters say "läpilyöntilujuus". Use the course's term (glossary) so that one quantity has one name.
- exercises.json:153 — "$1{,}5\cdot10^{7}\,\text{V}$ olisi salaman kokoluokkaa": a lightning voltage is usually given as $10^{8}\ldots10^{9}\,\text{V}$. "lähestyisi salaman jännitteitä" or "miljoonia voltteja, ei kipinä villapaidasta" would be safer.

## Checked
- Delta only: fy6-11-L1-10 (choices, solution, answers.py lines).
- Law: $E = U : d$ for a nearly uniform field, as in the brief, with the breakdown value $3{,}0\,\text{kV/mm}$ given in the task (MAFY row in the plan). The solution states the condition (uniform field) and why sharp points make the value an upper estimate. This is correct, and the level suits it (C).
- I recomputed it: $U = 15\,\text{kV} = 1{,}5\cdot10^{4}\,\text{V}$, decade 4. R1: the mantissa 1,5. R2: $d = 4\ldots6\,\text{mm}$ gives $12\ldots18\,\text{kV}$, all $10^{4}$.
- Wrong choices: 100 V over 5 mm gives $0{,}020\,\text{kV/mm}$, 150 times weaker (right). 1 kV over 5 mm gives $0{,}2\,\text{kV/mm}$, 15 times weaker (right). $3{,}0\,\text{MV/m}\cdot5\,\text{m}$ gives $1{,}5\cdot10^{7}\,\text{V}$, decade 7 (right).
- There is exactly one correct choice, and `answer` matches its text.
- The solution is symbolic first ($U = Ed$) and gives a rounding reason (1,5 < 3).
- Hash read at the start and at the end: the same.
