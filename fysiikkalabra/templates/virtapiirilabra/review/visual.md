VERDICT: FAIL
CONTENT-HASH: ca71c4339184

## Blocking
- [Major] Picture view, presets "Virran ja jännitteen mittaus" and "Jännitteenjako", 390 and 1280 (lab.js `drawMeter`, `way`) — the new detour also fires when the probe is beside the meter on the far side from its socket. The red lead loops left, vanishes behind the voltmeter and comes out on the right. It reads as two leads plugged into the meter's sides, in a picture meant to teach the voltmeter connection. — Detour only when the probe is above the meter on the socket's own side: add `&& (g.h1[0] - mx) * Math.sign(ex - mx) > 0` to the condition. The load curve keeps its detour; the other two presets get their clean leads back.

## Polish
- [Minor] Load curve picture, both widths — the ammeter box covers the rheostat's upper end, its black terminal on the corner. — Make the loop one column wider or move the rheostat down one edge.
- [Minor] fi Käyttöohje — "napauttaa komponenttia komponenttiriviltä" repeats itself. — "Voit myös napauttaa komponenttirivin painiketta, niin komponentti sijoitetaan vapaaseen paikkaan."

## Checked
- Round-2 findings resolved: load-curve probes clear of both meters, real lamp label two lines beside its lamp, short-circuit wording.
- Own board captures at 390 and 1280: load, measure, divider, parallel with real lamp, series.
- Packet shots: diagram-p_load-390, fi-1280-preset5 and preset6, fi-390-diagram-open.
- Diff of lab.js and language files since the last review; built lab.js matches the source.

## Scores
illustrations 3 · typography 5 · Finnish 4 · accessibility 4
