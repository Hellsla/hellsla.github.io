VERDICT: FAIL
CONTENT-HASH: 68357d80694c15bc

## Blocking
- [Major] inquiry.json `mass-data` hint 2 (capture stage-tutki-390-1) — the display formula `m_parts = 2 · 1.007825 u + 2 · 1.00866…` is still one unbroken row and is cut off at the card edge at 390 px; the final digits and the `u` are not visible — a formula that has to be scrolled to is clipped, the round 1 finding is not fixed — break it into an aligned block: `m_parts &= 2 · 1.007825 u \\ &\quad + 2 · 1.008665 u`.
- [Major] inquiry.json `fe-binding` hint 2 (capture stage-sovella-390-1/-2) — the first row `Δm = 26 · 1.007825 u + 30 · 1.00866…` is clipped at the right edge although the `\quad` break was added; the row is too long for the hint card's inner width — put each product on its own row: `Δm &= 26 · 1.007825 u \\ &\quad + 30 · 1.008665 u \\ &\quad − 55.934936 u \\ &= 0.528464 u`. Check that the same row in the solution Substitution (sovella-390-2, it just fits) has room on a 360 px phone.

## Polish
- [Minor] Explorer graph at 390 px (fx-1-390) — tick labels and the `^{4}He`, `^{2}H`, `^{56}Fe` labels are small, about 9 px; consider a larger label size for the phone.
- [Minor] Opening illustration (top-390) — no text, dark background; fine, but the figure palette note says paper `#f6f1e6`; for the teacher, not a defect.

## Checked
- All five contact sheets (#1–#55).
- Opened in full: stage-tutki-390-1 (mass-data hints, solution start), stage-sovella-390-1 and -2 (iron task, hints, solution), stage-selita-390-1 (formulas, ladder figure), fx-1-390 (explorer).
- Contact sheet only: hero, qbars, tarkista, match and say components, teacher notes, 1280 px stages (hint and display formulas fit there).
- Capture stamp matches the hash above.

## Scores
illustrations 4 · typography 3 · Finnish 4 · accessibility 4
