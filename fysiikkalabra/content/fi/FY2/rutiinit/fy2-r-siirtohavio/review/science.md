VERDICT: PASS
CONTENT-HASH: ac1e174ff357dc79

## Blocking
None.

## Polish
- `perille` and `lahetys` still count the share's two figures, while `havio` treats the shares as exact; one reason in all three would be more uniform. The answers are the same. (Carried over, not part of this change.)

## Checked
Re-review of one change: the sentence in all six situation texts of each language (fi, en, fi-easy) saying that the green arrow is the energy delivered and the orange arrow the transmission loss.
- Picture opened: in both rows the green arrow carries 96 % / 91 % and the orange one 4 % / 9 %, so the sentence is right in both contexts and all three variants. The arrow widths look proportional to the shares by eye (not measured).
- The sentence agrees with the picture's alt text, the principle step (energy sent = delivered + loss), the formulas and the error feedback. It gives no answer away: the student still picks the right row and share. Same meaning in the three languages.
- All 499 packet rows recomputed with own formulas (answers and error values): no numerical difference. The `havio` rows now show h = 4 and 9.
- Read in full: the three language files, the diff and the picture. The rendered page was not opened. The hash was computed from the current files with `reviews.py rutiini-hash` and matches.
