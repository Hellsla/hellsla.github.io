VERDICT: PASS
CONTENT-HASH: 2d618a6c30d933c3

## Blocking
(none)

## Polish
- assets/sims/fy1/fy1-2/sim.js:18 — the sim uses d0 = 119,0 AU (Burlaga 2019), while the packet's teacher brief says 119,7 AU; the lesson numbers (142,2 AU on 1.1.2026, 142,6 AU on 15.2.2026) follow the sim and are consistent with each other. Make sure the source note names the d0 actually used.

## Checked
- Delta: the correct option's feedback now gives the model value for a named date (15. helmikuuta 2026, $142{,}6\,\text{AU}$) instead of "noin 142,5 AU". I recomputed it with the sim's own model (d0 = 119,0 AU, v = 15,341 km/s, 2659 days) and got 142,6 AU. The 1.1.2026 value of 142,2 AU in the other options agrees.
- Naming the date lets the student reproduce the number in the sim. The comparison with JPL's 143,05 AU (distance from Earth, about 1 AU tolerance) is unchanged and still correct.
- Reasoning, misconception repair and the significant-figures remark are unchanged; the Finnish is correct ("15. helmikuuta 2026", unit with LaTeX). The earlier PASS holds.
