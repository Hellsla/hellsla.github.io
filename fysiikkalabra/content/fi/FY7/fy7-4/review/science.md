VERDICT: PASS
CONTENT-HASH: 64ff5926fdb11e08

## Blocking

## Polish
- lesson.md, *Kaiutin* — "joten kelaa ei työntäisi mikään" is looser than the model answer: the forces on the parts still act, only their sum is zero — "joten kelaan ei kohdistuisi kokonaisvoimaa" (C).

## Checked
- Delta: `decimals: 2` for `lukema` in both experiments. Recomputed with m = m0 + IlB sin α / g (magnet A 0.080 T, 5.0 cm): 246.52 g at 3.0 A, 247.75 g at 6.0 A, 244.08 and 242.85 g at the negative currents, 246.52 g at 30°, 245.30 g at 0°.
- Two decimals are needed: with three significant digits the table would show 247 and 248 g and hide the change; they agree with the balance's stated 0.01 g step, the readout, and the 1.22 g, 2.45 g, 0.0240 N and 0.080 T of the model answer.
- The table code of this branch does not read `decimals` for measured keys yet (templates/inquiry.js); the shared change that reads it (0a268700e6) must be merged for the fix to show.
- Pictures swing, motor and speaker (webp and label positions in the source) recomputed as I × B: force left; right-hand panel force down; motor × side down, • side up, anticlockwise; speaker force to the cone on both sides. All right.
- Hash identical at the start and the end.
