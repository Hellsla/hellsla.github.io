VERDICT: PASS

Delta science review of the FY1 language edit, `git diff f127a512 HEAD -- content lessons`. All of `vanha-uusi.md` read; source files opened where the pair alone did not settle it.

## Pairs checked (600)
fy1-1 110, fy1-2 52, fy1-3 50, fy1-4 67, fy1-5 50, fy1-6 44, fy1-7 62, fy1-8 55, example exam 19, Sovella 8, routine exercises 8, shared `reason_prompt` 1, easy Finnish 67, English 7.

## Script
- Coverage: every VANHA string is in the base version and every UUSI string is in HEAD. The changed lines not explained by a pair are figure label and alt-text lines following the `figures.py` rows; one English alt text ("At every arrow the factor grows a thousandfold") also changed, correctly.
- All changed JSON files, every field compared: no id, `correct`, `answer`, `tolerance`, `unit`, mistake value, table datum, key order or list length changed. The only non-text differences are Finnish source strings used as keys in `figures.json` and `kalvot_figures.json`, same count and order.
- Numbers and `$...$` formulas in every changed string or line: all equal except (1) fy1-1 lesson.md:157, Finnish and easy Finnish, label box x 80 to 74 and width 440 to 452, following the longer label; (2) words inside `\text{}` in the fy1-1 and fy1-2 figure labels; (3) fy1-2/44, "1000" written "tuhat". All explained.
- Recomputed for the reworded ratios: 6.5e4, 400 and 100 (Sun and Moon), 70, 445, 674, 40 (1 mg / 25 ug), 40 000, 250, 0.24 (Jupiter/Earth), 4.3 (sound), 2.1 uncertainties (fy1-8/47), 2.2 (exam k2). All agree.

## Findings
None of class A or B.
- Inverse ratios (fy1-3/36, 49, 50, 59; fy1-7/25, 54, 59; fy1-6/28, 29) keep the right direction and agree with task, answer and solution. fy1-3-L1-08 now asks for ruler / calliper = 100, matching its formula line.
- Multiple choice: the same option is correct in every changed item, the others stay wrong, and no new wording gives the answer away.
- Conditions kept: air resistance (fy1-6/18, 23), extrapolation (fy1-4/18, 45, 47, 56), comparison at equal volume (fy1-7/23, 44).
- fy1-5/39 corrects a real slip: VANHA said neither motion may be neglected.

## Not physics, for the author
`content/fi/FY1/fy1-7/review/checks.txt` changed in this diff from `ok build`, `ok inquiry (59 passed, 0 failed)` to `FAIL build`, `FAIL inquiry`. I did not investigate the cause; rerun the checks before merging.
