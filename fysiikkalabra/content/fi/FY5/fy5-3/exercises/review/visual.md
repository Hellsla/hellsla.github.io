VERDICT: FAIL
CONTENT-HASH: c1fe3d3f7bf2174d

## Blocking
- [Major] fy5-3-L1-12, exercises.json choice "$10^{6}\,\text{m/s}$" feedback — the formula is corrupted: `$v \approx 1{D}7\cdot10^{{6}}\,\text{{m/s}}$` (stray `{D}` and doubled braces from a format-string slip) — KaTeX renders "1D7" in the student-visible feedback of a wrong choice, so the correction shows broken notation (the capture shows only the correct-choice feedback, the source line 170 shows the defect) — write `$v \approx 1{,}7\cdot10^{6}\,\text{m/s}$`.

## Polish
- (none)

## Checked
- Captures fy5-3-open-exercises-1280-11 and -12 (3-12 task, correct-choice feedback, full solution, Vastaus, Järkevyys): KaTeX clean, chains aligned at `=`, no clipping. The defect above was found in exercises.json, since wrong-choice feedback is not open in the captures.
- Other exercises not re-reviewed (delta).

## Scores
illustrations 5 · typography 3 · Finnish 4 · accessibility 4
