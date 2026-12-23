VERDICT: PASS
CONTENT-HASH: d313c0945fcd76cd

## Blocking
(none)

## Polish
Carried over from the previous PASS (9ac250c89bdec6f3), not re-inspected:
- [Minor] solutions (task 1 b, task 3 e) — lists written with "- " show as hyphen lines — use real markdown lists.
- [Minor] "Pisteytä oma vastauksesi · enintään 19 p" (also 14 p, 16 p) wraps between number and p at 390 px — non-breaking space.
- [Minor] task 1 b model figure (skier) — label G_x sits on the box outline — move it outward.

## Checked
- Targeted check at the coordinator's request, not a full review: git diff of tasks.json (one symbol in the task 3 d criterion, F_ka to F_avg).
- Own 390 px capture of preview/en/FY4-sovella with the marking list open: F_avg renders, matches tasks.json lines 408–413 and the English solutions; no KaTeX errors, page width 390 px. No F_ka left in the preview page's source.
- Other figures and captures not reopened.

## Scores
illustrations 4 · typography 4 · Finnish 5 · accessibility 4

## Note
1280 px checked 2026-12-23: git diff 74fb528ca8^ HEAD shows no changed sovella content file in en, so there was no changed spot to inspect; the page loads without script errors. No finding.
