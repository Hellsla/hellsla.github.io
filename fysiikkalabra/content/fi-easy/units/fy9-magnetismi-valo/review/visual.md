VERDICT: PASS
CONTENT-HASH: a540ed7c3a0e55cf

Delta review of s10–s16 (previously PASSed at 02ea8484). This round covers the layout re-break (display blocks in rubric criteria and solutions). Rest unchanged. Built the unit; check_layout.py OK at 360 and 390 px (only the one known clipped formula in docs/clipped-formulas/FY9.tsv); no horizontal overflow at 360/1280 on any language. Rubric screenshots opened at 360 px for the Finnish page (s12, s14, hints and solutions open); the en and fi-easy rubric captures could not be completed in the browser session, so those two rest on the layout check, the identical re-break and the same templates.

## Blocking
- none

## Polish
- [Minor] s12/s14 rubric .text rows: a display block sits in a bordered box inside a criterion row, inline formulas in the neighbouring rows are unboxed; readable and uncramped at 360 px, consistent enough with s1–s9.

## Checked
- fi: s12 and s14 rubric rows at 360 px (hints and solutions open): formulas unclipped, aligned, point toggles not crowded.
- check_layout.py fy9-magnetismi-valo at 360 and 390 px: OK for fi, en, fi-easy.
