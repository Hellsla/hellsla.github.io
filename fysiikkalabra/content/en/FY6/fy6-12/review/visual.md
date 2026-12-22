VERDICT: PASS
CONTENT-HASH: a31c18f7436e176c

## Blocking
(none)

## Polish
- [Minor] sim-390 (en) — the green "E" label sits right against the first field arrow and the upper plate at 390 px, and the "E" and "F" labels are small. This was already so before the restyle, because no positions moved. A few pixels of offset in a later pass would help.
- [Minor] sim-390 / sim-t50-390 — the dark gradient on the E_p bar is darker at its left edge. It stays well readable, and the 500 eV label above it is unaffected.

## Checked
- Delta review of the restyle only (sim.js drawing). The audit composite fy6-12-ennen-jalkeen.png shows every 360, 390 and 1280 state, before and after.
- fy6-12-koko-360.png and fy6-12-koko-1280.png (audit folder; these are the Finnish page).
- review/shots/fy6-12-sim-390.png and fy6-12-sim-t50-390.png (en, current for the hash).
- At 360, 390 and 1280 the plates, shadows, lit proton and electron, white-edged arrowheads and the dashed halo lines are legible. The red force, blue velocity, green field and orange E_k keep their project colours.
- No clipping or overlap is new. The positions are unchanged from before.
- The en readout and canvas use decimal points ("5.0 cm", "1.60 · 10^-15 N", "323.2 ns"), not commas. I checked this only in the en 390 captures.
- Text, labels, axes and units: unchanged, not re-judged.

## Scores
illustrations 4 · typography 5 · Finnish 5 (en page, no text change) · accessibility 4
