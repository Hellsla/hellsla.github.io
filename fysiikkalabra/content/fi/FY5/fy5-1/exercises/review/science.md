VERDICT: PASS
CONTENT-HASH: ed42917cfda53fda

## Blocking

## Polish
- content/fi/FY5/fy5-1/exercises/solutions.md:149 — the L2-06 Kaava still splits the bracket of its last row by hand (`m_B r_B \\ &\qquad - m_C r_C`) — write it on one row and let the layout wrap it (carried over, not part of this diff).

## Checked
- Judged only the diff, the last sentence of L3-01 Järkevyys, in the context of the whole solution.
- The new sentence is right. For a fixed vertical force the arm is the pedal's horizontal distance from the axis, and it is largest (0,175 m) when the crank is horizontal and points forward. The old claim about how hard a cyclist pushes did not follow from the calculation, and it is gone.
- The sentence agrees with the task's question ("sama voima"), with the Periaate and with the Vastaus (87,5 Nm horizontal, zero when vertical).
- Recomputed: 500 N · 0,175 m · cos 45° = 61,87 Nm, maximum 87,5 Nm. answers.py and exercises.json give 61,9 Nm.
- The hash was the same at the start and the end.
