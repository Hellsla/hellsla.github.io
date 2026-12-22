VERDICT: FAIL
CONTENT-HASH: d84c17c57e82

## Blocking
1. **On a phone, tapping a part seems to do nothing.** At 390×844 the settings panel opens at y 910–1154, and at 360×640 at y 862 and below, so it is entirely off screen; only a dashed outline appears. The visible hint never says to tap a part or the switch (only the collapsed Käyttöohje does), and the start circuit has an open switch.
   - Fix: after a tap (not a drag) on narrow screens, `panel.scrollIntoView({block:'nearest'})` (the meters stay visible at both sizes), or show the panel as a bottom sheet. Fewer empty grid rows on phones would also help.
   - Fix: add to `hint` (fi, en, fi-easy): "Napauta komponenttia, niin voit muuttaa sen arvoja. Kytkimen napautus sulkee tai avaa sen."

## Polish
- Loading a ready-made circuit keeps the old table rows. New readings join them in one graph and fitted line, which can give a false E and R_s for the unknown battery. Clear the table on preset change, with undo, or ask first.
- "Tyhjennä taulukko" cannot be undone. Let Kumoa restore the rows.
- With one meter, after the first save the hint disappears and no graph appears. Keep "Kuvaajaan tarvitaan kaksi mittaria" under the table.
- With identical points (saved twice without changing anything), the fit is ticked but no line appears. Say "Muuta piiriä mittausten välillä".
- Circuit diagram: the voltmeter's reading box covers its "+" and part of a lead. Move the box aside, and preferably draw the leads at right angles, as in textbook diagrams.
- Phone, load-curve preset: the "E = ?, R_s = ?" label covers the red lead.
- Käyttöohje: add that tapping a part in the parts row also places it, and that the row is swiped sideways on a phone.

## Checked
- Packet texts (fi, en, fi-easy); screenshots at 390 and 1280 px (presets, circuit diagram, open boxes).
- Built fi page in Playwright at 360, 390, 1280 and 1366 px: load-curve preset, tapping the rheostat, four saved readings, graph and fit, preset change. Graph and equation are legible on a phone, there is no page-level sideways overflow at 360 or 390 px, and the desktop side panel works well.
- Not checked: real-finger dragging, keyboard use, screen reader.
