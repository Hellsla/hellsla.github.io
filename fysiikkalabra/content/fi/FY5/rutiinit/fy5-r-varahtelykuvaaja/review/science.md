VERDICT: PASS
CONTENT-HASH: 36db19e84447a3ce

## Blocking
None.

## Polish
- `kuvaaja-c` (T = 1600 ms): the curve ends at 1980 ms, just before the second crest (2000 ms), so "huipusta seuraavaan huippuun" cannot quite be read there. The zero crossings at 0 and 1600 ms give T exactly. Extending the curve to 2000 ms, or naming the zero crossings, would help.

## Checked
- Round-1 Blocking 1 fixed: horizontal, frictionless surface stated in every variant and language, so the spring is unstretched at equilibrium and F = kA is the greatest spring force.
- Round-1 Blocking 2 fixed: the check now compares the force with the force for a one-metre stretch.
- Recomputed with own code from A and T fixed per picture: all 24 hand tests, 1800 rows and every error value; no deviation. Smallest gap 48 %.
- Pictures against the template: A = 4.0, 3.0, 5.0 cm; T = 800, 1200, 1600 ms. Both can be read from the grid. The ms → s conversion in each `massa` variant matches its picture. No decimal separator is left in the pictures.
- m = kT²/(4π²) and the feedback texts are right.
