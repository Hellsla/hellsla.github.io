VERDICT: FAIL
CONTENT-HASH: 7a0433c8ed2ddaf4

## Blocking
- [Major] lessons/FY7/koe/figures.py, fy7-k7-graph (model answer 7a; seen at 390 and 1280) — the white box of the label "(2.0; 550)" covers the fitted line, so the line is visibly broken between about 2.3 and 2.8 — a model graph shows a two-piece line although the text says the line is not broken. NYT: `f.tex(ax.X(2.0) + 10, ax.Y(S7 * 2.0) - 22, r"(2{,}0;\ 550)", "start", INK, bg=True)` -> UUSI: same call with `ax.Y(S7 * 2.0) + 14` (label below and right of the point, clear of the line); check the capture.

## Polish
- [Minor] content/en/FY7/koe/tasks.json intro — the allowed tools differ from the box above it ("data booklet and graphing software"). NYT: "A calculator and a spreadsheet are allowed." -> UUSI: "A calculator, a data booklet, a spreadsheet and graphing software are allowed."
- [Minor] content/en/FY7/koe/tasks.json fy7-k7 a — NYT: "Fit to the points a straight line according to Wien's displacement law." -> UUSI: "Fit a straight line to the points in accordance with Wien's displacement law."
- [Minor] fy7-k4-sin — the origin has no "0" tick label. NYT: (none) -> UUSI: add $0$ at the origin.
- [Minor] template/lang (shared), part subtitles — NYT: "answer every item, at most 20 p." -> UUSI: "Answer every item, at most 20 p." (also "answer 2 of 4 tasks", "answer 1 of 2 tasks").

## Checked
- Read in full: tasks.json (k1–k7, all parts and criteria), solutions.md (all sections), figure alt texts.
- preview/en/FY7-koe.html, all details open: all 390 px tiles (whole page); all 4 figures at 390; 1280 px tiles 00–23 and 24–41 as thumbnails, tile 10 full size. Tiles 42–45 not opened.
- Own captures (scratchpad/caps/vis_fy7ks); no KaTeX errors or horizontal overflow. Values not recomputed (science).

## Scores
illustrations 3 · typography 5 · Finnish 4 · accessibility 5
