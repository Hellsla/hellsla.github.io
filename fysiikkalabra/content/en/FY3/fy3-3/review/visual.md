VERDICT: PASS
CONTENT-HASH: 1f4beb723ae7fe57

## Blocking
(none)

## Polish
- [Minor] content/en/FY3/fy3-3/inquiry.json, "Assumptions of the model" — "it is two-dimensional, the particles do not collide with each other." is now a comma splice. Fix: "it is two-dimensional, and the particles do not collide with each other."
- [Minor] same file, feedback to the wrong answer in prediction 2 — "the particles moving at the same speed" can now read as all particles sharing one speed. Fix: "In a smaller container the particles, moving as fast as before, simply hit the wall more often."
- [Minor] sim canvas at 360 and 390 px — the thermometer's value ("300 K") drops into the histogram panel, far from the bulb, and reads as a histogram caption. Fix: keep it above the panel, directly under the bulb.
- [Minor] sim histogram — the y-axis title "number" is terse. Fix: "number of particles".
- [Minor] sim canvas — the histogram has no text equivalent (the readout gives only the mean speed). Fix: one sentence in the model box or a canvas description saying that the distribution widens and shifts right as T rises.

## Checked
- Delta: histogram, mean-speed mark, different particle speeds, model text.
- Own captures of #sim at 360, 390 and 1280 px in five states (300 K/1,0; 100 K/0,5; 600 K/2,0; 600 K/0,5; 100 K/2,0 dm³): bars stay under 30, axes, ticks and labels read, nothing clipped or overlapping, no page errors or horizontal overflow.
- The mean mark agrees with the readout and moves with T; the shape does not change with V.
- Opened "Assumptions of the model" and stage-tutki-390-1.
- Not opened: theory, figures, example, exercises (untouched by the diff).

## Scores
illustrations 5 · typography 5 · Finnish 4 · accessibility 4
