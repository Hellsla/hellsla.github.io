VERDICT: PASS
CONTENT-HASH: 53c66744e27545f2

## Blocking

## Polish
- content/fi-easy/FY5/fy5-2/exercises/exercises.json:112 — L1-08, mistake 0,8: measuring from the right end also gives 0,8 m — add "Kummasta päästä mittaat?" (carried over).
- lessons/FY5/fy5-2/answers.py:49 — the L3-04 comment still ends "-> 4,6 m"; the solution rounds down to 4,5 m — update it (carried over).

## Checked
- Delta review: only the two formulas of the bench task (forgotten weight) and L3-05 changed in commit c8e480ef46.
- Script comparison of solutions.md before and after, without line breaks, alignment marks and the aligned/gathered name: identical, so no term, sign or symbol was gained or lost.
- Bench: the minus sign goes with the person's moment to the new line; N2 recomputed 209,9 N.
- L3-05: the plus sign goes with the person's term to the new line; limit 42,22 cm, angle 52,97° and the 0,528 m of the longer base recomputed.
- Other answers were not recomputed: task data and answers.py are unchanged since the passed version.
- Wording changed since the last report outside that commit (L1-06 feedback and solution, L2-05) judged too: net force zero leaves the centre of mass at rest, the point of application affects turning; N1 depends linearly on x.
- The shelf figure (teacher-approved, redrawn since) rendered from figures.py: d/2 along the base, h/2 along the front, centre of mass vertically above P; right.
- Hash the same at the start and the end.
