VERDICT: FAIL
CONTENT-HASH: f8e07d497e6c00fb

## Blocking
- [Major] assets/sims/fy4/fy4-14/sim.js lines 188–189; captures sim-t25-390, sim-t50/t100, sim-t25/t50/t100-1280 — the free-body diagram on the English canvas still labels air resistance $\overline{F}_\text{v}$ (hard-coded string), while the readout under it, the tables, text and figures say $F_\text{d}$ — one force has two symbols in the same simulation, and "v" is the Finnish subscript — take the canvas label from the sim's language strings, as fy4-17 does with `F_vastus` (fi and fi-easy $\overline{F}_\text{v}$, en $\overline{F}_\text{d}$), and use it in both `arrow` calls.

## Polish
- [Minor] theory-1280-2: the subheading "When the parachute opens" is left beside the rising/falling figure, with a clear gap before its paragraph below — keep the heading with its paragraph (shared figure-flow layout).
- [Minor] lesson.md Summary: "chapter Buoyancy" — write "chapter *Buoyancy*".

## Checked
- contact-1, -2, -5; sim-t25-390; example-390-1; theory-1280-2.
- figs 2–9, 11–14, 36–39 on the contact sheets (labels read F_d).
- the voimakuvio diagrams of the solutions, own render of preview/en/fy4-14.html with details opened: 20 diagrams, all F_d.

## Scores
illustrations 4 · typography 3 · Finnish (English) 5 · accessibility 4
