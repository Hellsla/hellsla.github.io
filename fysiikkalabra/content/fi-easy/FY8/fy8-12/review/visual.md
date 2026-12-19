VERDICT: PASS
CONTENT-HASH: 8f55126b61de61e8

## Blocking

## Polish
- [Minor] sim canvas, 390 px — the soft shadow under the bench and the highlight on the tube are subtle at phone size. They do no harm, so no change is needed.
- [Minor] carried over from the previous report (not new) — "enintään-arvo pyöristetään alas" is clumsy. Suggest "enimmäismäärä pyöristetään alas".

## Checked
- fy8-12-sim-390: the sim at rest. The gradients on the holder, bench, tube and counter work. The labels, the N and t readout and the controls are legible, with no clipping or overflow.
- fy8-12-sim-t50-1280: the sim running with gamma. The wavy photons have a white edge and stay legible, and the avalanche glow reads clearly. The counter display is intact.
- docs/audits/2026-12-19-sim-grafiikka-fy8/fy8-12-ennen-jalkeen.png: the before/after states at 360, 390 and 1280 px for gamma, beta, alpha and background. The alpha balls (purple) and beta balls (blue) with a short fading trail are clearly distinct from each other and from the gamma (orange), so colour coding is unchanged. They are readable against the plates, and the heat glow in the plate does not hide the labels. Beta and alpha look as intended at all three widths.
- The diff touches only sim drawing (graphics helpers) and no text, formulas or labels, so the theory pages were not re-read.

## Scores
illustrations 5 · typography 5 · Finnish 4 · accessibility 4
