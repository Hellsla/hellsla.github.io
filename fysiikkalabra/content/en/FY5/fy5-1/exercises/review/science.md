VERDICT: PASS
CONTENT-HASH: e89c558427e8fbf0

## Blocking

## Polish
- content/en/FY5/fy5-1/figures.json — the figure of L1-09 (exercises.json:115, fy5-1/ex-mutteri) has no English: the page shows the labels "mutteri" and "otekohta", and the accessible description is Finnish — add the translations of the description and the two labels. The task can still be solved from its text; major for the visual and language review.
- content/en/FY5/fy5-1/exercises/solutions.md:169 — L2-06 Formula splits its last row by hand (`m_B r_B \\ &\qquad - m_C r_C`) — write it on one row (carried over, not part of this diff).

## Checked
- Judged the diff only: the L1-07 wording, the `mistakes` of seven tasks, the L3-01 reasonableness sentence (read from git) and the figure ex-mutteri.
- L1-07: a horizontal string in the plane of the door, pulling towards the hinges, has a line of action through the hinge axis, so the lever arm and the moment are zero.
- Every mistake value recomputed from its wrong model: L2-01 30 and 24.57; L2-03 23 and 15; L2-04 200 and 400; L2-07 27 and 24.3; L3-01 87.5; L3-02 0.16; L3-03 24 and 0. Same values as the Finnish.
- Each English feedback names the error that gives its value; no value lies within 5 % of the right answer.
- L3-01: "the same vertical force gives the greatest moment when the crank is horizontal at the front" is right and replaces an unsupported claim about how hard a cyclist presses.
- ex-mutteri opened on the English page: d and α as in the task, no lever arm, answer not shown.
- Answers, units, tolerances and figure ids are the same as in the Finnish set (compared by script).
- Hash the same at the start and the end.
