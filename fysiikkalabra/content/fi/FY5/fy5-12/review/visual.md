VERDICT: PASS
CONTENT-HASH: fbf0baffbb14c60f

## Blocking

## Polish
- [Minor] sim.js, "Näytä solmuviivat" checked — the dashed measurement line turns from white to black and is weaker on dark water (probably p5's stroke cache after `c.restore()` in the nodal block) — use `p.push()/p.pop()` there so it stays white.
- [Minor] inquiry.json `howto` — the new phase slider and the line's distance $L$ are not introduced — add, e.g., "Liu'uilla voit muuttaa myös viivan etäisyyttä $L$ ja lähteiden vaihe-eroa."
- [Minor] exp-koe-1/koe-2 at 390 px — the locked $L$ and phase sliders are greyed without the "(vakio)" note that $d$ and $\lambda$ get — show the same note.

## Checked
- Delta: sim-390, sim-1280, stage-tutki-390-1 and -2, lab-1280, exp-koe-1-390-1 and -2, exp-koe-2-390-1.
- Own temporary 390 px renders of preview/ with changed slider defaults (outside the repository): L = 2 and 10 cm, x = ±11, phase 0,25 and 0,5, d = 2 and 10, nodal lines on: no clipped or colliding labels, lines and P stay in the tank.
- Dragging and keyboard movement not operated; judged from the diff only.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
