VERDICT: PASS
CONTENT-HASH: b65fde5f50d263f7

Delta over the previous PASS (700394fe3b08ebcb): only the fy2-k5 tick detail in tasks.json changed (one formula split into two $...$ parts before ≈ so it wraps on a phone; no number or word changed), checked with git diff. No new captures; the caller reports check_layout.py passing at 360 and 390 px. Checked and Scores below are from the previous review.

## Blocking
- none

## Polish
- [Minor] koe rubric, panel-share detail — a bare fraction 5325/15 000 stands alone — write it as a chain ending "≈ 36 %".
- [Minor] koe rubric, data-centre detail — "GWh = 10^6 kWh" lacks the 1 — "1 GWh = 10^6 kWh".
- [Minor] koe rubric, wind d) — "E = osuus·P·8760 h" is unevenly spaced around the first dot — set "osuus" as a symbol or add thin spaces.

## Checked
- screenshot.py captures only Finnish for this page, so I built the fi-easy preview and captured every rubric myself (?ratkaisut=1) at 390 and 1280 px: 6 rubrics, 100 ticks.
- No overflow or raw LaTeX; inline fractions readable.
- Change is the rasti criteria only; the rest of the exam was not re-reviewed (the floating navigation in captures is a capture artefact).

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
