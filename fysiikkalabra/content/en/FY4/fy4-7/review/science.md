VERDICT: PASS
CONTENT-HASH: 5f5479c35daa0b11

## Blocking

## Polish
- lesson.md:78 — "decreases by $g$ every second": $g$ is an acceleration, not a change of speed — "decreases by $9.81\,\text{m/s}$ every second".

## Checked
- Scope of this pass: only the change since the last PASS (the energy bar label in sim.js and lang/en.json) was re-checked; the rest of the lesson was not reviewed or recomputed again. Polish is carried from the previous report.
- sim.js: only the text of the third bar's label changed; its value, colour, scale and the motion model are untouched.
- The label is $E_\text{mech}$, also the symbol in lesson.md and inquiry.json (before: the Finnish $E_\text{mek}$), the same symbol as in the readout; the bar shows the mechanical energy.
- Captures at 390 and 1280 px, 1.0 kg, no friction: 0.20 J + 1.80 J = 2.00 J, and ½·1.0·2.0² = 2.00 J.
- The packet says full, but the hash of the version before this change equals the one passed earlier (8342112fb97dd985), so nothing else changed.
