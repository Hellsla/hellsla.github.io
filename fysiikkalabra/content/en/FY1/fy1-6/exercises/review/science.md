VERDICT: PASS
CONTENT-HASH: de878252d56dabf6

## Blocking

## Polish
- content/en/FY1/fy1-6/exercises/solutions.md:231 (fy1-6-L2-08) — the delta took the "pulled harder but harder to set in motion, the effects cancel" reasoning out of the L2-08 option feedback (forces are FY2/FY4; the lesson says the reason comes later with forces), but this paragraph still gives that reasoning, right after the new sentence calling g an experimental result. The physics is correct, so this is not blocking, but the solution and the feedback now explain it differently — drop the first sentence of the paragraph or say it belongs to a later course, same in Finnish.
- content/en/FY1/fy1-6/exercises/solutions.md:109 (fy1-6-L3-02) — still open from the previous report: the Formula block stops at t2 = v2/g; add the row t2 = v2 t1/v1 so the simplification reaches the end before substitution.

## Checked
- Hash recomputed with --exercises --lang en at start and end: de878252d56dabf6, unchanged.
- exercises.json L1-06/L1-07 hunk: only the order of the options changed (the page shuffles them anyway); the texts, feedback and correct flag are unchanged. Exactly one correct option of four in L1-06, L1-07 and L2-08 (counted by script).
- L2-08 changed distractors: "heavier ball falls faster" and "lighter ball easier to set in motion" are both really wrong; the new feedback is right (no air resistance, same g, an experimental result) and fits FY1 scope.
- L2-06 Formula: v = kt + b now matches the Principle and the reading of the intercept. b = k t0 holds for release from rest at −t0, so t0 = b/k = 2.0/9.8 = 0.20 s is unchanged and correct.
- L2-08 model answer: v = 9.81·2.0 = 19.62 → 19.6 m/s; the added sentence agrees with the lesson's statement that the equality of g is an experimental result.
- No numbers, units, answers, tolerances or answers.py lines are in the diff.
