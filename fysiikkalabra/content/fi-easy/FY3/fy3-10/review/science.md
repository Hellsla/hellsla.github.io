VERDICT: PASS
CONTENT-HASH: 520bb360e1b564f0

## Blocking
None.

## Polish
None.

## Checked
- pV = nRT is stated for an ideal gas, with kelvins and pascals. Limits of the model are said.
- Recomputed: 0.2075 mol, R = 8.30 J/(mol·K), N = 50, ratio 3.0 and the mistake values. 2640 kg and the example's amounts agree.
- Simulation run in Chromium with its own code and the plain Finnish strings, outside the built page (the page build was too slow to wait for); no script errors. Two-second averages of p/p_ref follow (N/100)(T/300 K)(100 %/V): five settings with model values 1, 2, 1, 2 and 3 gave means within about 2 %, single readings within about 5 %.
- While the pressure settles, the measured key is missing from the adapter, so a table row cannot take a premature value. It returns after 0.5 s of simulated time.
- The reset button works from the keyboard. Normal speed runs 1.0 s of simulated time in 2 s, as the text says.
- The 2D box is a fair model: pA = NkT gives the same proportionalities.
- The hash was the same at the start and the end.
