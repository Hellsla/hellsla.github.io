VERDICT: PASS
CONTENT-HASH: fb3a4e1a6dbbb516

## Blocking

## Polish
- [Minor] sim histogram, Tutki at 1280×720 — the canvas shrinks to about 384 px, so tick and axis labels are about 8 px (the "300 K" subscripts smaller); `k` in sim.js follows `#sim-root` width, not the drawn canvas width. — Compute `k` from the canvas's clientWidth, or draw the histogram text at `ts(14)`.
- [Minor] inquiry.json sim `model` — "se on kaksiulotteinen, hiukkaset eivät törmää toisiinsa." has lost its conjunction. — "se on kaksiulotteinen, eivätkä hiukkaset törmää toisiinsa."
- [Minor] sim histogram — the "keskinopeus" line and label use the thermometer's red, although they mark a speed. — Use the velocity blue `#1971c2`.
- [Minor] sim at 390 px — the current "$300\,\text{K}$" under the thermometer sits well below the bulb, level with the histogram, and reads as a stray label. — Use a smaller offset than `ts(46)`.
- [Minor] sim at 600 K — the red column still pokes a few pixels above the tube's rounded top (carried over). — Clip the liquid to the tube.

## Checked
- Delta: sim (speed histogram, taller canvas) and the model text (read in the diff; its box was not opened).
- Recaptured at this hash and opened: sim-390, sim-1280.
- Opened just before the hash moved from 9fd86b49e3de01bf (the difference is only the `simState` key in sim.js, nothing drawn): lab-1280, exp-exp-1-390-1, stage-tutki-390-2.
- Own temporary captures (removed): 100 K / 0,5 dm³ at 360 and 390; 600 K / 2,0 dm³ at 390 and 1280; Tutki viewport at 1280×720 and 390×740.
- Histogram labels are LaTeX, with no clipping, overlap or overflow in those states. Controls stay in view at 1280×720.
- No motion frames were produced (sim_motion: "none found"); the running picture was not checked from t25–t100 frames.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
