VERDICT: PASS
CONTENT-HASH: 89237c3ae082015f

## Blocking

## Polish
- [Minor] sim canvas, lasing state — the soft glow under the photons in the rod is faint at 360 px; the photons still read, so this is optional. Do not enlarge the glow.

## Checked
- Delta review of the simulation graphics (sim.js: spheres, glass rod, lamp glow, beam, shaded bars, graph marker).
- Opened `review/shots/fy8-7-sim-390.png` and `fy8-7-sim-1280.png`. These are the resting state: labels, bars, graph and controls are intact, nothing is clipped, and the readout and legend are unchanged.
- Opened `docs/audits/2026-12-20-sim-grafiikka-fy8/fy8-7-ennen-jalkeen.png`. It shows all five states (start, over threshold, full power, no mirrors, two levels) at 360, 390 and 1280 px, before and after.
- Opened `fy8-7-pari-390.png`. It shows the lasing state in detail.
- In the lasing state the beam has a bright core in a soft glow, the rod glows along its axis, and the "lasersäde" label stays clear of the beam and is not clipped. The photon waves, atoms (orange excited, blue ground) and the graph marker are all distinct, and the colours keep their meaning.
- The mirrors fade when removed, and the "ei peilejä" state reads correctly.
- Not opened: the theory and exercise captures. The diff leaves them untouched, and the four opt-* figures were approved by the teacher.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 5
