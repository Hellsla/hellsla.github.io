VERDICT: PASS
CONTENT-HASH: 85babed793e3

## Blocking
None. The earlier finding is fixed: on a phone, tapping a part now scrolls its settings into view (checked at 390×844 and 360×640, with the circuit still visible above), and the visible hint says to tap a part or the switch.

## Polish
- Circuit diagram: the voltmeter's leads are diagonal. Textbook diagrams draw them at right angles; consider that in a later round.

## Checked
- Updated packet texts, the diff of lab.js, and the new screenshots (tap on lamp at 390 px; circuit diagrams of the load-curve and measuring presets). The reading boxes and labels no longer cover the voltmeter's "+" or leads in these.
- Built fi page in Playwright at 360 and 390 px: tapping the rheostat, two identical readings (shows "Muuta piiriä mittausten välillä"), one meter (shows "Kuvaajaan tarvitaan kaksi mittaria"), preset change clears the table, Kumoa restores it, also after "Tyhjennä taulukko".
- Not checked: real-finger dragging, keyboard use, screen reader.
