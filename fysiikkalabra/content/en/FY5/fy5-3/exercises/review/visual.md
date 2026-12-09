VERDICT: FAIL
CONTENT-HASH: 0fadde09b9614a1d

## Blocking
- [Major] fy5-3-L1-12, exercises.json line 170 (choice $10^{6}\,\text{m/s}$ feedback) — template residue in the math: `$v \approx 1{D}7\cdot10^{{6}}\,\text{{m/s}}$` renders as a KaTeX error or garbled text when a student picks this option; the figure should be about 1.7e6 — the wrong-option feedback is the teaching moment and is unreadable — replace with `$v \approx 1.7\cdot10^{6}\,\text{m/s}$` (single braces, no {D}).

## Polish
- [Minor] fy5-3-L1-12 — correct-choice feedback says "4.6·10² m/s" while the head estimate gives 4.4·10²; align or say "about 4.5·10²".

## Checked
- Opened fy5-3 open-exercises-1280-11 and -12 (3-12 task, correct-choice feedback, full solution). Source of all four choice feedbacks and the solution read in the packet; the broken feedback is not shown in captures (only the correct choice was open) and was confirmed in exercises.json. Aligned rows, units, answer block fine.

## Scores
illustrations 5 · typography 2 · Finnish 4 · accessibility 4
