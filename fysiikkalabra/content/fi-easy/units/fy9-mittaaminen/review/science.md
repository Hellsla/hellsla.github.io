VERDICT: PASS
CONTENT-HASH: 466500469ead8733

Full review, round 6 (fi-easy). Since round 5 (PASS e96f0567727860ed, commit c183fe06e) the only change is math layout (git diff c183fe06e HEAD): long formulas in inquiry "Työ pinta-alasta" (Järkevyys), "Kirjoita koevastaus" (model), Sovella s9 c (model answer, conclusion criterion) and s10 (model answer, calculation criterion) are split into `aligned` rows.

## Blocking
None.

## Polish
- Round-5 Polish items (s8 b uncertainty credit for the quadratic fit; answers.py `s8-c-times` 3,67 against text 3,6) are untouched by this change and still stand.
- Not physics, for the developer: CLAUDE.md says long chains stay one inline chain in the source and `mathlayout.py` makes the rows ("Never split a chain by hand"); these edits split them by hand in the source. The values are unaffected.

## Checked
- Every changed line compared old against new: no number, sign or unit changed except as described. The minus signs in s9 c ($-0{,}003\,\text{s}^2$) and s10 ($-2{,}99\,\text{m/s}^2 \cdot 6\,\text{s}$, result $-2{,}9\,\text{m/s}$) survive the row break as leading `- ` on the continuation row, so the rows still read as one expression.
- Työ pinta-alasta, Järkevyys: $\tfrac12 k$ distributed over the bracket is algebraically identical; recomputed $\tfrac12 \cdot 75 \cdot 0{,}120^2 - \tfrac12 \cdot 75 \cdot 0{,}040^2 = 0{,}54 - 0{,}06 = 0{,}48\,\text{J}$, equal to the trapezoid $6{,}0\,\text{N} \cdot 0{,}080\,\text{m}$; $k = 3{,}0/0{,}040 = 75\,\text{N/m}$. Unit now written N/m inline instead of a fraction: same unit.
- Koevastaus check: $\tfrac12 \cdot 2{,}0 \cdot 6{,}0^2 = 36\,\text{m}$, matches the area $\tfrac12 \cdot 6{,}0 \cdot 12$.
- s9 c: $4{,}04 \cdot 1{,}50 - 0{,}003 = 6{,}057 \approx 6{,}06\,\text{s}^2$, $T = 2{,}46 \approx 2{,}5\,\text{s}$. Rubric row omits the intercept (as before), $6{,}06$ either way.
- s10: $15{,}0 - 2{,}99 \cdot 6 = -2{,}94 \approx -2{,}9\,\text{m/s}$; $30{,}0 + 37{,}5 = 67{,}5\,\text{m}$.
- Points and rubric keys unchanged (only `detail` strings edited). All other content identical to round 5, which passed.
- `units.py hash fy9-mittaaminen --lang fi-easy` 466500469ead8733 at the start and at the end.
