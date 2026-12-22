VERDICT: FAIL
CONTENT-HASH: 85babed793e3

## Blocking
- [Major] Picture view, preset "Pariston kuormituskäyrä", 390 and 1280 (lab.js `preset`, p_load) — the moved voltmeter's black probe lies across its own red socket and reads as plugged into it; the black lead shrinks to a small loop. The red probe also covers the ammeter's plus terminal. The picture shows wrong wiring. — Keep the probes clear of both meters: move the ammeter one edge right (`'h', 2, 0`, wire on `'h', 1, 0`), make the loop three rows tall and put the black probe on [1, 3].
- [Major] Real lamp label "6,0 V; 500 mA", "Lamput rinnan", both widths and views (lab.js `labelOf`) — the single wide line no longer fits beside its lamp. It sits below and left, under the battery's "6,0 V", and reads as a second battery value. (My earlier one-line suggestion caused this.) — Return to two lines (6,0 V over 500 mA), which fit beside the lamp.

## Polish
- [Minor] fi Käyttöohje — "osariviltä" reads as "partial row". — "komponenttiriviltä".
- [Minor] fi short_ideal — "erisuuruiset ideaaliset paristot" does not say what differs. — "lähdejännitteiltään erisuuruiset ideaaliset paristot".

## Checked
- Earlier findings resolved: voltmeter plus sign clear, handle rings only when selected, R named, meter hint conditional, unknown-battery label clear.
- Packet shots: diagram-p_load (390, 1280), diagram-p_measure-390, tap-lamp-390, fi-390, fi-390 and fi-easy-390 diagram-open, en-1280-diagram-open, fi-1280-preset5 and preset6 (preset6 shows the old probe placement: stale).
- Own captures of the built page: load preset picture close-ups, fitted graph, real lamp (390, 1280, diagram), voltmeter selected, diagram zooms, short circuit, en unknown battery.
- Diff of lab.js and the three languages' texts.

## Scores
illustrations 3 · typography 5 · Finnish 4 · accessibility 4
