VERDICT: PASS
CONTENT-HASH: a5fe2f9f33c6a811

## Blocking
- none

## Polish
- [Minor] inquiry.json howto (fy2-3 simulation) — "15 minuutin välein" is a plain quantity; "$15\,\text{min}$:n välein" matches the rest of the paragraph. Not blocking: the unit is a written word, not a symbol, and the meaning is clear.

## Checked
- Re-checked at 390 px, emulated touch, slider of device B: handle, label and graph agree at 900 and 30 min; both can be set; drags give only quarter hours; the slider does not move during a drag and the 15 min step is about 2 px; an arrow key still steps 1 min. The 1280 px view was checked in English only.
- After B 918: the new how-to text opened at 390 px; it matches the slider behaviour, wraps cleanly, no overflow or KaTeX errors. The earlier polish on one-minute steps is resolved. The drag checks above are from the commit before (sim unchanged).
- Not tested on a real phone.
- Carried over, not re-opened: model note, 13 W feedback, figures, theory.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
