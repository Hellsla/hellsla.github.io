# Visual audit: fy9-ympyraliike (unit, en), round 1, full
CONTENT-HASH: 32211944e22a42fd (start and end)

## Critical
None found.

## Major
- [Major] Investigate graph (`fy5-6/vr`, tutki 1280-1) and numeric task `aineisto` — evidence: answer 11.98 h, tolerance 0.07 h (0.6 %); the graph has gridlines at 1 km/s and 5 000 km, so a student reading GPS as about 26 000 km and 4 km/s gets about 11.3 h and is marked wrong; hint 3 uses `3.9 \cdot 10^{3}\,\text{m/s}` (about 11.9 h) while the solution uses `3.87\,\text{km/s}` (12.0 h) — the task needs a reading precision the figure cannot give, and hint and solution disagree — widen the tolerance to about 0.4 h (or add finer gridlines and a marked GPS value), and use one value in hint and solution.

## Minor
- [Minor] `geo` figure (selita-1280-2, cropped) — the label `6 h later` is crossed by the dashed orbit and its `6` touches the line; `r ≈ 6.6 R` runs over the orbit — move both labels clear of the orbit.
- [Minor] `tilanteet` figure (selita-390-3) — the `\overline{G}` label of the hump panel sits on the dashed panel divider; the hump box floats above its arc without touching it; the fraction in `= m\dfrac{v^2}{r}` touches the `m` — shift the label, lower the box, add `\,`.
- [Minor] unit.md "where $$\gamma = … $$ is the gravitational constant" — the sentence is cut by a display formula, with "where" alone on a line and a lower-case continuation (selita-1280-5) — put the sentence before the display or make γ inline.
- [Minor] unit.md "(`\text{N/kg}`, that is `\text{m/s}^2`)" for g — project convention is g always in m/s², never N/kg — write "(`\text{m/s}^2`)".
- [Minor] Terms: Stop-and-think question and recognition chart say "normal acceleration", the formula table and text "centripetal acceleration" (a_n is both); teacher.md names stages "Apply", "Problems", "Theory summary" and "Check your understanding", while the page says "Examples", "Exercises", "Theory", "Test and assess" — use the page's names; gloss "centripetal (normal) acceleration" at first use.
- [Minor] teacher.md — "0–5 min", "(75 min)" are plain numbers with units; unit labels beside answer fields ("Nm", "h", "km/h") are plain text (shared component) — `$0\text{–}5\,\text{min}$`.
- [Minor] `fy5-4/kuvaaja` — the feedback cites 2.0 and 8.0 m/s², but those values are not ticks (ticks every 3) — add 2 and 8 to the guide lines.

## Checked
Opened: contact-1..5, top/intro 1280, selita 1280-1..5 (kartta, geo, tilanteet, kaarre, formula tables, derivations), selita 390-2, 390-3, tutki 1280-1 (graph, hints), sovella 1280-1 and -3 (graph, solution blocks), exercises 1280, teacher notes contact sheets. Not opened at full size: contact-6 and 7, tarkista, remaining sovella parts. The two solution graphs `s3-ft` and `s3-lin` have no capture (closed solutions); I checked their SVG source only (axes, ticks, points consistent, labels LaTeX, points distinct from the line): looks correct, unseen.
Other: hero reads well at 390 px; velocity blue, acceleration orange, force red are consistent. KaTeX renders cleanly, with no red source and no horizontal overflow seen.

## Scores
illustrations 4 · typography 4 · Finnish (English prose) 4 · accessibility 4
