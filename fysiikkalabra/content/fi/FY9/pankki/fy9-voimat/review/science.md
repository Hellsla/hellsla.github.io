VERDICT: PASS
CONTENT-HASH: 6b4d83853421bd00

Delta review 2026-12-26 (117.8: F_d / F_b in English); the rest not re-judged.

## Blocking
None.

## Polish
None.

## Checked
- Merge-order condition: this PASS holds only if the FY4 pull request (branch claude/korjaukset-fy3-4, commit 8318467e85) is on `main` before this change. English p-15 shows the figure `fy4-14/pudotus`, which on today's `main` still says F_v while the task says F_d. The bank's hash does not cover that figure, so no check enforces the order.
- Round 2: the branch's English fy4-14 figures.json has "v" → "d" and "F_v" → "F_d". The bank page built with that file was read and p15-360.png looked at: F_d = 0, F_d < G, F_d = G, both arrows and the alternative text say F_d; the velocity labels are still v. No F_v is left on the page.
- p-15: figure, feedback and solution now agree; at terminal velocity the arrows F_d and G are equally long and a = 0.
- Compared with origin/main by script: in the bank only the force subscript differs; no number, sign, unit or formula changed.
- Every replaced symbol is a skydiver's air resistance (p-15, the 75 kg and the 80 kg task); no F_d collision.
- The car figure `fy4-3/auto` already shows F_d.
- Recomputed: 75 · 9.81 = 736 N; 80 · (9.81 − 4.0) = 465 N. The texts agree.
