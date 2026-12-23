VERDICT: FAIL
CONTENT-HASH: ee5f5268315f37e1

## Blocking
- [Major] GM figure (`assets/pics/fy8/fy8-12-gm.webp`) — no thin window is drawn: the left end is the same thick metal wall as the others, "ikkuna" floats above the corner and β passes through solid wall — the text and the aria-label say there is a thin window, so the figure contradicts them — draw a distinct thin membrane where β enters (as `figures.py` `gm` does) and point the label at it (needs new figure approval). This predates the latest wire and battery fix.
- [Major] `lesson.md`, "Ionisaatio siirtää säteilyn energiaa aineeseen" — the new $W$ sentence separates "Se on enemmän kuin…" from the $34\,\text{eV}$ it refers to; "Se" now reads as the symbol or the irrotustyö — changes the meaning — write "Tämä $34\,\text{eV}$ on enemmän kuin molekyylien ionisaatioenergia, …" or move the $W$ sentence after that explanation.

## Polish
- [Minor] GM figure — the red dot (positive ion) is unlabelled and not in the aria-label — name it "ioni" or describe it.
- [Minor] GM figure — some avalanche dots are grey and others blue with no explanation — draw all electrons blue.

## Checked
- Delta: GM figure and the $W$ paragraph, captured from the built preview at 390 and 1280 px (figure alone, in context, paragraph); figure also at 4× at 1280 px.
- Battery polarity (+ to wire), unbroken wire lead and the free "lanka (+)" label are fine.
- Compared with `docs/audits/2026-12-23-fy8-gm-putki/sivu-fy8-12-gm-1280-ennen.png`.
- Not opened: other captures, untouched by the diff.

## Scores
illustrations 3 · typography 4 · Finnish 3 · accessibility 4
