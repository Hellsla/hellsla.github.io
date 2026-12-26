VERDICT: FAIL
CONTENT-HASH: 74c64be883195e14

## Blocking
- [Major] assets/sims/fy4/fy4-17/sim.js, force diagram in motion (default birch in water, 390 px; own captures at 40–450 ms after start) — the F_v label sits against G's label on the same line and reads as one expression "G F_v" through most of the run. When F_v is small it is only a dot (also aluminium in mercury) but keeps its label. The stamped sim-t25/t50 captures miss this because F_v is below the 1 px threshold at those instants. — Ambiguous notation in the diagram the student reads while the cube moves. — Draw F_v and its label only when the arrow shows a shaft and head (e.g. `Math.abs(FvDrag) * S >= 16 * U`; the readout keeps the value). Put the upward F_v farther right (`D.x + (narrow ? 48 : 30)`, as for N) so the labels are clearly apart.

## Polish
- [Minor] sim exp-2, sim-390 — the arrow finding of the last round is resolved enough: G, F_p and F_noste now show shafts and can be compared. Pine and birch G are still short, with much empty space in the diagram.
- [Minor] inquiry.json sim `text` — "Oikealla näkyy kuution voimakuvio" is wrong on a phone, where the diagram is below — "Näet astian ja kuution voimakuvion."
- [Minor] inquiry.json experiments — "Kirjaa mittaus" versus "Simulaation lukemat" — write "Kirjaa lukemat".
- [Minor] figure ydin, left panel (fig-3-390) — the F_noste label almost touches the G arrow — move it a few units left.

## Checked
- sim-390, sim-t25/t50/t100-390, sim-1280, lab-1280, exp-1/2/3/4-390-1.
- contact-1 (fig-1–4, fig-25–27), fig-3-390, theory-1280-1/2, example-390-1, open-tarkista-1280-3.
- Own captures of the built preview (sim.js identical) at 360 and 390 px: birch and aluminium in water moving, pine and aluminium in mercury.
- Other changed check and model descriptions judged from the diff only.

## Scores
illustrations 3 · typography 3 · Finnish 4 · accessibility 3
