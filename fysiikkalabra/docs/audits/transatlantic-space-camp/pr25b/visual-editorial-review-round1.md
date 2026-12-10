VERDICT: FAIL
CONTENT-HASH: n/a (audit packet, no lesson hash)

## Blocking
1. [Major] sim-boxes-open-360.png, "How the calculation works" — the display line `\tau = Cd/(kA) = 6.35\cdot10^{3}\,\text{s} = 106\,\text{min}` runs to the card's right edge and the final "min" is cut or touches the border. The line `A the area and d the thickness.` also reaches the edge. A clipped result is unreadable on a phone. Fix: break the chain into aligned rows (`\tau = Cd/(kA)`, then `= 6.35\cdot10^{3}\,\text{s}`, then `= 106\,\text{min}`), or put the result on its own line. Re-run check_layout.py at 360 px with the boxes open. The packet's "OK" evidently did not catch this.

## Polish
1. [Minor] canvas arrows (sim-running-*) — each arrow has a doubled arrowhead ("<<" and ">>") and the tails start inside the layer outline, so it reads as a rendering artifact. Draw one head per arrow, starting at the outer edge of the layer.
2. [Minor] Units are inconsistent. The canvas shows `W/(m·K)`, but the model, calc and howto text use `\text{W}/(\text{m}\,\text{K})` and `\text{J}/(\text{kg}\,\text{K})`. The model box also writes `J/(kg·K)` with a dot. Use `\cdot` everywhere, as the project does. The canvas shows k = 0.0260 but the sources give 0.026 (two figures); show `0.026`.
3. [Minor] The readout "T = … **at** t = …" has a bold plain word "at", and t is in minutes while τ is in hours. Bold only the values, or drop "at" and use "t = …, T = …". Give τ and t one unit, or note it. Also, "Moon at night" in the howto vs "Lunar night" on the control: use one term.
4. [Minor] At 1280 px the canvas fills only about 55 % of the card width and leaves an empty band under the colour scale and to the right. Scale the canvas to the card, or centre it. The 30-word lead sits under the closed boxes instead of above the picture, so it reads like a stray footer. This is a template matter; refer to the shared component.
5. [Minor] The slider has no end values (min and max thickness), so a student cannot tell the range. "A run that lasted at least 10 min" appears in prose without saying that shorter runs are dropped on purpose. Say so in the howto.

## Checked
- Opened sim-running-360, sim-running-1280, sim-boxes-open-360 and sim-boxes-open-1280 in full. The simulation source and CSS were not opened; the figure-level findings come from the captures only.
- Graph: both axes carry quantities and units (`T / °C`, `t / h`). The dashed earlier runs are distinct from the current solid run, and `T_out` is marked. Good.
- Colour scale with marker, P in red and T in black: consistent with the project convention.
- Text: natural English, one voice, no AI filler. Order in calc is principle, equation, example, interpretation. Numbers in the example are consistent (kA, Cd, τ = 106 min, P = 3.17 W).
- Controls are readable and large enough on a phone; the three boxes close and open without overflow except as in Blocking 1.
- Alt text and aria were not examined (screenshots only).

## Scores
illustrations 3 · typography 3 · Finnish n/a (English text, 4) · accessibility 3
