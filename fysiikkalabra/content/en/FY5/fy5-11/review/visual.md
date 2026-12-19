VERDICT: PASS
CONTENT-HASH: 8f14ff1a4ce02b27

## Blocking

## Polish
- [Minor] sim-t50-1280 — at t = 2.7 s the reflected pulse is already drawn on the rope, but the readout still says "The reflected pulse has not returned yet" (and "outgoing pulse" y = +3.0 cm). Not new in this diff. For science: check that the readout text matches the moment the pulse has turned.
- [Minor] sim-390 — the Situation label sits above the select, level with neither the select nor the Start button (carried from the previous report, not new).

## Checked
- Delta: only sim.js drawing (rope scene, handle, wall, free-end pole, rope shading, water gradient, wall shadow in the basin).
- Opened docs/audits/2026-12-19-sim-grafiikka-fy5/fy5-11-ennen-jalkeen.png: all six situations (fixed end, reflected fixed, reflected free, wall with Huygens, gap, obstacle) before and after at 360, 390 and 1280 px.
- Opened fy5-11-sim-390 (controls and readout) and fy5-11-sim-t50-1280 (rope, reflected inverted pulse at the fixed end).
- Findings: the new shading is subtle and clean. Labels ($v$, $b$, $\theta$, $P$, $\alpha$, $\beta$, "fixed end", "free end") are unchanged and unobscured. The pulse stays clear on the rope. Wavefronts, wavelets and normal lines are untouched. Velocity blue and angles green stay as before. The controls and the readout were not changed.
- Not opened: the page's figures and theory (not changed by this diff).

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
