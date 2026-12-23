VERDICT: PASS
CONTENT-HASH: 3c1856ae39f859db

## Blocking
- none

## Polish
- [Minor] inquiry.json howto (fy2-3 simulation) — "steps of 15 minutes" is a plain quantity; "steps of $15\,\text{min}$" matches the rest of the paragraph. Not blocking: the unit is a written word, not a symbol, and the meaning is clear.

## Checked
- Re-checked at 390 px, emulated touch, slider of device B: handle, label and graph agree at 900 and 30 min; both can be set; drags give only quarter hours; the slider does not move during a drag and the 15 min step is about 2 px; an arrow key still steps 1 min. The English caption no longer folds into an extra box (390 and 1280 px); the earlier polish is resolved. One 1280 px view (mouse drag to 900).
- After B 918: the new how-to text opened at 390 px; it matches the slider behaviour, wraps cleanly, no overflow or KaTeX errors. The earlier polish on one-minute steps is resolved. The drag checks above are from the commit before (sim unchanged).
- Not tested on a real phone.
- Carried over, not re-opened: model note, 13 W feedback, figures, theory.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
