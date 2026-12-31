VERDICT: FAIL
CONTENT-HASH: 85caad3c0104fdd0

## Blocking
- content/en/KE1/ke1-2/exercises/exercises.json:325 — the answer box of the number task (L2-04, page 2-12) shows the Finnish unit "mrd €", while the task, chart text and solution say "bn €"; an English reader does not know "mrd" — set "unit": "bn €". check_i18n requires symbol units to equal the Finnish ones, so "mrd" also has to be added to WORD_UNIT in scripts/check_i18n.py:41 (shared file, its own pull request); then confirm that a typed "bn €" or a bare number is accepted.

## Polish

## Checked
- 20 exercises, 8/7/5; levels as in the Finnish set; none repeats the example.
- Choice feedback names the error for each distractor.
- L2-04 solution is symbolic first; 0.29 x 15.8 = 4.6 with two figures.
- Task figures (pipette, collection box, path map, life-cycle gaps, advertisement, sources, chart) are labelled in English and legible at 390 px.
- Level 3 model answers can be followed and do not overclaim from the data.
