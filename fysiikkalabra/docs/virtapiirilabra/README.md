# Virtapiirilabra

A free-building DC circuit lab for Ruukkilabra (work queue 72, teacher 2026-12-09): batteries, resistors, rheostats,
lamps, switches, ammeters and voltmeters on a grid board, with a button that shows the same circuit as a circuit
diagram, ready-made circuits, and a table and a graph of the meters' readings with a fitted line.

It lives here, outside the site, until the teacher decides where it goes (work queue 72.2). No lesson or page uses it.

## Files
- `model.js`: the circuit solver, pure physics with no page code (`window.CircuitModel` / `module.exports`).
  Tested by `tests/models/virtapiirilabra.test.js`, which CI runs through `scripts/test_models.py`.
- `lab.js`, `lab.css`: the board, the palette, the two views, the property panel and the measurements (SVG, KaTeX
  labels, no library).
- `strings.fi.js`: every text of the lab. At placement these move to `lang/fi.json` (`sims.virtapiirilabra`).
- `index.html`: a page for trying the lab on its own. It loads KaTeX and the fonts from `templates/vendor`.
- `ui.test.js`: the browser test (Playwright for Node). It is not in CI yet; run it by hand.

## Try it and test it
```bash
cd fysiikkalabra && python3 -m http.server 8765
```
Then open `http://localhost:8765/docs/virtapiirilabra/index.html`.

```bash
cd fysiikkalabra && python3 scripts/test_models.py virtapiirilabra
```
```bash
cd fysiikkalabra/docs/virtapiirilabra && node ui.test.js
```
`node ui.test.js --shots <folder>` also writes screenshots at 1280, 768 and 360 px.

## How the board works
- A part sits on the edge between two neighbouring points; a wire runs along the edges. An ammeter dropped on a wire
  takes its place, so it is in series.
- The voltmeter stands in a cell and has two leads. Dropped on a part it measures across it; each probe can be dragged
  to any point. The red probe is plus.
- Four wires that meet in a point are joined. A tap on the point makes a bridge: the level wire crosses the upright
  one without joining it. Another tap joins them again.
- A battery and a resistor can be made unknown: the values are drawn by lot and hidden until *Näytä arvot*.
- *Tallenna mittaus* writes every meter's reading to the table. A column belongs to a meter's name ($I_1$, $U_2$).
  Two columns make the graph; the line is a least-squares fit, shown as $U = k \cdot I + b$ with units.
- Nothing is stored: the circuit and the table live in the page and are gone when it is closed.
- A finger that starts on a part, a point or a probe works the board; a finger that starts on empty board scrolls the
  page (`touchstart` in `lab.js`).

## Keyboard and screen reader
- With the board focused: S / Shift+S steps through the parts and wires; arrows, R, F, P, Delete act on the chosen one;
  J starts the wire cursor (arrows move, Enter starts and ends drawing, B bridge, Esc leaves).
- A hidden live region (`.vl-say`) says what the keys did: the part, its value or reading, the cursor's point; a saved
  measurement is read out. It is not a full description of the circuit.

## The model
- Wires, closed switches and batteries with $R_\text{s} = 0$ have no resistance. The solver joins what they connect into
  rigid groups (a union-find with potential offsets), so no small made-up resistance is needed. A loop of such parts whose
  source voltages do not cancel is a short-circuited ideal battery: its parts get no values and the lab warns.
- One unknown potential per group, solved by Gaussian elimination. A battery with internal resistance is a current source
  beside a conductance; a real lamp is solved by Newton iteration.
- The current in a resistance-free part comes from a second solve inside its group, where parallel wires share the
  current in inverse proportion to their length.
- Real lamp: $R(U) = R_\text{k} + (R - R_\text{k})(|U|/U_\text{n})^{0{,}6}$ with $R_\text{k} = R/12$, the same model as lesson fy6-3.
- A rheostat is a resistor from $0\,\Omega$ to its largest value (10 Ω, 100 Ω or 1 kΩ); at zero the solver treats it as
  a wire.
- Meters are resistors that show a reading: ammeter 1 mΩ to 1 Ω (default 10 mΩ), voltmeter 10 kΩ to 10 MΩ (default 10 MΩ).
  An ammeter across a part therefore short-circuits it, and a voltmeter in series nearly stops the current.

## Known limits
- A part takes one edge of the grid.
- A screen reader user hears one part at a time, not how the parts are joined.
- A probe cannot sit on a bridge (it could not say which of the two wires it touches); a bridge under a probe is joined.
- A lamp does not burn out and a battery does not run down.
- On a board packed full, value labels can overlap.

## Open for placement (72.2)
Where the lab goes on the site (`SIJOITUS.md`: the options, with pictures; the teacher decides); translations; the browser test in CI; the three reviews.
