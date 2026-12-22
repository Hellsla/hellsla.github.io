VERDICT: PASS
CONTENT-HASH: 064757156ef45165

## Blocking
(none)

## Polish
- [Minor] sim canvas, battery symbol — the battery keeps a hard white rectangle behind it, which now shows against the warmer gradient at 360/390/1280 px (it did so before too). Fill it with the bench colour or leave it out.
- [Minor] sim canvas, circuit wires — the soft shadow looks like a grey rectangular band on the left and bottom wires at 390 px. Lower its alpha a little.
- [Minor] sim graph, current-point marker — the halo behind the red ring slightly blurs the blue dot and the ring where they overlap the line (390 px). The dot stays clear; lower the halo alpha if the teacher wants it crisper.
- [Minor] sim canvas, breakdown state — the spark ("läpilyönti") is paler than before. It is still easy to see at 360, 390 and 1280 px. Keep its saturation, or raise it a bit.

## Checked
- Delta review. The change is drawing code only, so I judged it from the teacher-approved before/after composites. I did not open the per-figure captures, because the diff changes only the simulation canvas.
- Opened fy6-13-ennen-jalkeen.png (air, glass and breakdown states at 360, 390 and 1280 px), fy6-13-koko-360.png, fy6-13-koko-1280.png and fy6-13-pari-390.png.
- Labels $+Q$, $-Q$, $\overline{E}$, $d$, $U_0$, $W$ and the axis units are in the same places and stay readable. Nothing is clipped or overlapping.
- Colour roles are kept: field green, charges red and blue, graph line blue, energy area orange. Contrast is the same or better.
- Controls, readout and layout below the canvas are unchanged. check_layout is clean in the packet.
- Not checked: other languages (en/fi-easy) beyond the pari/en-390 file, which I did not open. The captures are marked stale for the other reviewers, not for this delta.

## Scores
illustrations 4 · typography 5 · Finnish 5 (no text changed) · accessibility 4
