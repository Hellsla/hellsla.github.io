VERDICT: PASS
CONTENT-HASH: fda5f071b98d91d9

## Blocking

## Polish
- [Minor] inquiry.json experiment 1 (lab-1280, stage-tutki-390-1) — "1,0 dm³:iin" is plain text beside KaTeX quantities (untouched reviewed text). — "$1{,}0\,\text{dm}^3$:iin".
- [Minor] sim histogram (lab-1280) — the "keskinopeus" line and label use the thermometer's red, although they mark a speed. — Use velocity blue `#1971c2`.
- [Minor] sim at 390 px (stage-tutki-390-1) — the current "300 K" under the thermometer sits well below the bulb and reads as a stray label. — Use a smaller offset than `ts(46)`.
- [Minor] sim histogram on a low laptop window (carried over, not re-measured) — tick labels become very small when the canvas shrinks. — Compute `k` from the canvas's clientWidth.
- [Minor] sim at 600 K (carried over, not re-checked) — the red column pokes above the tube's rounded top. — Clip the liquid to the tube.

## Checked
- Delta: the "Mallin oletukset" text. "se on kaksiulotteinen, eivätkä hiukkaset törmää toisiinsa" is correct Finnish and resolves my earlier finding.
- Own temporary captures with that box opened from preview/fy3-3.html, at 390 and 1280 px: no clipping or overflow.
- Surrounding layout: lab-1280, stage-tutki-390-1, stage-tutki-390-2.
- No figures changed; none re-inspected. No motion frames exist.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
