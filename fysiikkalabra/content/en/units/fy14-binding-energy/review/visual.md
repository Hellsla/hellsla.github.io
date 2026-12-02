VERDICT: FAIL
CONTENT-HASH: d1995c9372aa6f9c

## Blocking
- [Major] inquiry.json `fe-binding` solution, Formula (sovella-390-2, sovella-1280-2) — one display line holds three formulas, and the third is a bare fraction $\dfrac{B}{A}$ with no right-hand side; at 390 px the line runs past the box and "B = Δ…" is cut off — the formula the student needs ($B/A=\Delta m\,c^2/A$) is clipped on a phone and incomplete on a laptop — put each formula in its own `aligned` row (`\Delta m = …`, `B = \Delta m \cdot c^2`, `\dfrac{B}{A} = \dfrac{B}{A}` written out as `\dfrac{\Delta m \cdot c^2}{A}`), as the worked example's Formula block does.
- [Major] inquiry.json `mass-data` hint 2 (tutki-390-1) and `fe-binding` hint 2 (sovella-390-2/contact #15) — the inline sums "$m_\text{parts} = 2 \cdot 1.007825\,\text{u} + 2 \cdot 1.0…$" are cut off at the card edge at 390 px — a number the student must read is unreachable, and the packet's rule is that a formula to be scrolled to is clipped — move the formula to its own line so the layout can break it after `+` (display `aligned` with `&\quad + …`), as hint 3 of D–T does.

## Polish
- [Minor] fig `qbars` at 390 px (selita-390-3) — the fission panel's "Q" bracket sits against the right edge of the figure and touches the 1957 MeV label; fusion's Q mark is thin and orange — move the Q bracket inward, 12 px margin.
- [Minor] fig `ladder` (selita-390-1) — labels "add", "released", "4He nucleus" and the u values are about 10 px on a phone, smaller than the rest of the page — enlarge the label font to 24 px units or shorten the labels.
- [Minor] explorer (fx-1-390) — the graph's axis numbers and "peak", "fission" labels are about 8–9 px at 390 px — acceptable on a canvas, but enlarge tick text if the canvas allows.
- [Minor] `dt-q` prompt (sovella-390-3) — "in MeV." wraps alone on the last line; the prompt could say "in $\text{MeV}$" next to "Calculate the energy" to avoid the orphan.

## Checked
- Contact sheets 1–5, all opened.
- 390 px: top/intro (contact #1–2), tutki-1 (mass-data), fx-1 (explorer), selita-1 (theory, ladder), selita-3 (qbars), sovella-2 (iron task, solution), sovella-3 (D–T task, hints).
- 1280 px: sovella-2 (iron solution, formula and substitution rows). Other 1280 captures only via contact sheets (hero, theory, tarkista, teacher, fx).
- Teacher notes (contact #28–30, #54–55): readable, no clipping.
- Hero, ladder, qbars figures judged at 390 px; the hero at 1280 px in the contact sheet only.

## Scores
illustrations 4 · typography 3 · Finnish (English text) 4 · accessibility 4
