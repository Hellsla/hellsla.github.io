VERDICT: PASS
CONTENT-HASH: 6dfc8d8b7392a345

## Blocking

## Polish
- [Minor] sim-1280, sim-t100-1280, lab-1280: the fullscreen button covers the top of the last digits of the "osumia/s" label (shared layout, not from this delta; the value is also in the readout). Move the canvas label a few px down or left.
- [Minor] Tutki, "Kirjaa mittaus" pressed while the readout says "mittaus tasaantuu…": the shared message `exp_no_value` ("Simulaatio ei anna mitattavaa arvoa.", read from the source, not captured) does not say to wait. Suggested: "Mitattavaa arvoa ei vielä ole. Odota, että lukema tasaantuu, ja kirjaa sitten."

## Checked
- Delta: the adapter leaves out `pMeasured` while the measurement settles; canvas, readout and controls unchanged.
- Opened contact-1, sim-390, sim-1280 (settling: "mittaus tasaantuu…", no value above the bar), sim-t25-390, sim-t100-390, sim-t100-1280, lab-1280, exp-exp-1-390-1, exp-exp-2-390-1.
- Settled states show numbers on the bar and in the readout (no "null" or "NaN"); surrounding layout survived.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
