VERDICT: FAIL
CONTENT-HASH: 6b4d83853421bd00

Delta review 2026-12-26 (117.8: F_d / F_b in English); the rest not re-judged.

## Blocking
- **A** (internal consistency), English p-15 "Skydiver's terminal speed": the task shows the figure `fy4-14/pudotus`, whose English version still has F_v (labels "F_v = 0", "F_v < G", "F_v = G", two arrows, and the alternative text). The feedback and solution now say F_d; the step "Reading the figure" names an arrow F_d that is not in the figure. Before the change they agreed. Fix: the English fy4-14 figure must get F_d (its `figures.json` and lesson, the FY4 session's files) before or together with this change, or p-15 keeps F_v until then. The audit README does not list this dependency.

## Polish
None.

## Checked
- Compared with origin/main by script: in the changed text lines only the force subscript differs; no number, sign, unit or formula changed.
- Every replaced symbol is a skydiver's air resistance (p-15, the 75 kg and the 80 kg task).
- p-15 found in the built page preview/en/fy9-voimat-pankki.html and in `content/en/FY4/fy4-14`: its figures.json has no "v" → "d" row, unlike fy4-3.
- The car figure `fy4-3/auto` already shows F_d. No other figure of the bank shows air resistance.
- No F_d collision in any task.
- Recomputed: 75 · 9.81 = 736 N; 80 · (9.81 − 4.0) = 465 N. The texts agree.
