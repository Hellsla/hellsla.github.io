VERDICT: PASS
CONTENT-HASH: da82a8a9e7bc03b5

## Blocking

## Polish
- exercises/solutions.md:463–469 (L1-10) — the row divides by the rounded 5,126 · 10⁻¹⁹ J but shows the six-digit value of the unrounded 5,1264 · 10⁻¹⁹ J. A student who uses the printed numbers gets 387,53 nm, which rounds to 388, not 387 — write W = 5,1264 · 10⁻¹⁹ J on both rows.
- lessons/FY8/fy8-1/answers.py:45 — the comment says 387,6 nm -> 388 nm; the line itself gives 387,499 and the key is 387 — correct the comment.

## Checked
- Round: 1.
- Delta review: the two result rows of L1-10 judged.
- Recomputed: hc / (3,20 · 1,602 · 10⁻¹⁹ J) = 3,87499 · 10⁻⁷ m = 387,499 nm, so 387 nm is the right rounding, and the key agrees.
- The task's tolerance covers 388 nm too; the physics and the answer are unchanged.
- Hash the same at start and end.
