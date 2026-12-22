VERDICT: PASS
CONTENT-HASH: 2f3683a8c7c15c51

## Blocking
- none

## Polish
- [Minor] fy4-7-sim-t25-390 / t50-390 — at 390 px the label $h_{\text{max}} = 0.204\,\text{m}$ crosses the ramp's edge and sits next to the cart; the position is unchanged from before the redraw (the before/after sheet shows the same), so it is not a regression — move the label right or above the dashed line when next touched.
- [Minor] sim readout — "$h_{\text{max}} = \dots\,\text{m}$" placeholders before the first run are shown as ellipses; fine, optional hint text.

## Checked
- fy4-7-sim-390, sim-t25-390, sim-t50-390, sim-t100-1280 (en captures, current for the hash).
- docs/audits/2026-12-18-sim-grafiikka-fy4a/fy4-7-ennen-jalkeen.png (360/390/1280, five states) and fy4-7-en-390.png (fi beside en).
- Delta: wall/floor, shaded ramp, cart with gloss and wheels, velocity arrow with white edge (blue stays distinct from the orange/green/grey bars), lit energy bars with thin edge, panel edge. No label, position or text moved; the canvas texts, units and KaTeX labels survived. Bars and numbers agree in every state; E_k orange, E_p green, E_mech grey stay legible.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
