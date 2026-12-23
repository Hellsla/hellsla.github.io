VERDICT: PASS
CONTENT-HASH: c08bc3c483d962f9

## Blocking
(none)

## Polish
- [Minor] task 7 b data table at 360 px — the table is 16 px wider than its list item and reaches the card's right border (right edge 346 px, card 344 px); the values stay readable and the page does not scroll sideways — make it a vertical table (N, d as columns).
- [Minor] tasks.json k7 a — "Suunnittele, miten … Suunnittele mittaus niin, että …" repeats the instruction verb — "Suunnittele, miten yhden arkin paksuus voidaan määrittää viivoittimella niin, että poikkeava tulos huomataan. Kerro, mitä mitataan ja miksi."
- [Minor] solutions.md k6 d Sijoitus — the last line "11,6 · 3,6 km/h ≈ 42 km/h" sits left of the aligned rows above — write it as its own step beginning "v ≈".

## Checked
- Own Playwright captures of preview/fi-easy/FY1-koe.html (exams are captured in fi only), every details box open, 360 and 1280 px.
- Opened the 360 px sheets 1, 3–6 (tasks 1 and 3–7, including the changed intro, k1 a, k3, k4, k5, k6 b, k7 a), 1280 px sheet 3, fig-1…5 and the 7 b table.
- Not opened: 360 px sheets 2 and 7 and the other 1280 px sheets.
- Automated: no KaTeX errors, no raw TeX, no page-level horizontal overflow at 360 or 1280 px. check_a11y.py was not run.
- Delta 82341cc00b (k4 b opening and the Given line): own captures of the task 4 card from the preview page at 360 and 1280 px; both render cleanly and name students 1–5. The other items above were seen before this change.

## Scores
illustrations 5 · typography 4 · Finnish 5 · accessibility 4
