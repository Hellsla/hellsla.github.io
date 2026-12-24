VERDICT: FAIL
CONTENT-HASH: b2a86a3554661773

## Blocking
- [Major] figure fy5-2/tikkaat-voimat (L3-04), lessons/FY5/fy5-2/figures.py, `ladder_fbd` — at 360 px the ladder's left edge line and the grey leader run through the subscript of the label G_lad — the force name is hard to read — move the label up into the free space: in the `G_t` call use `lab=(-48, -64)` and replace `f.line(235.0, 247.5, 257.5, 247.5, MUTED, 1)` with `f.line(232, 213, 258, 243, MUTED, 1)`; recapture at 360 px in all three languages.

## Polish
- none

## Checked
- Delta: the English ladder force diagram captured at 360 px from a fresh preview with solutions open (and enlarged); G_pers, N_w, N, f, s and axes clear; no KaTeX errors.
- L3-04 task a), answer line and aria text read in the source.

## Scores
illustrations 3 · typography 4 · Finnish 4 · accessibility 4
