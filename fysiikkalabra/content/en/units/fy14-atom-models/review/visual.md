VERDICT: FAIL
CONTENT-HASH: 9c356604b07e5331

## Blocking
- [Major] inquiry.json `closest-approach` solution (captures stage-sovella-1280-3, sovella-390-4) — The Unit conversions and Substitution chains are clipped on the right at both 390 px and 1280 px. The `kq_1q_2` row ends at "= 1.823 · 10" and loses "^{-26} J·m". At 390 px the `E_k` row ends at "= 1" and the `q_2` row at "= 1.266 ·", so the results are unreadable. — The student cannot read the computed values, and the solution is incomplete. — Write each chain as its own plain `$...$`, without the `${...}$` wrapper that seems to defeat mathlayout.py's row splitting. One quantity per formula, for example `$E_\text{k} = ...$` and `$q_2 = ...$` as separate sentences. Then re-run `check_layout.py --width 360` with the solutions open.

## Polish
- [Minor] closest-approach solution, Substitution — the numbers are substituted without their units, which differs from the worked example. Add `\,\text{C}` and `\,\text{N}\cdot\text{m}^2/\text{C}^2`.
- [Minor] "Example 3" and "Example 4" under Esimerkit: the tasks are numbered like worked examples. This is the shared template, so no action.
- [Minor] unit.md and the other texts: the `\ ` spacing in units (`13.6\ \text{eV}`) is not the thin space `\,` that the rules ask for, in untouched text. Change to `\,` the next time the text is edited.

## Checked
- Contact sheets were not needed. Opened: stage-sovella-390-3, -390-4 and -390-5, stage-sovella-1280-3, and stage-tarkista-390-3.
- The absorb choice, the find-error task and the check-explain task (prompt, word bank and sentence starters) read cleanly. The options and feedback sit inside their cards.
- No figures changed this round. I did not reopen the figures or the teacher.md captures, so I give no verdict on them.

## Scores
illustrations 4 · typography 2 · Finnish 4 · accessibility 4
