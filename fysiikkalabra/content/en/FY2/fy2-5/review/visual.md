VERDICT: FAIL
CONTENT-HASH: bb281240237b2f03

## Blocking
- [Major] Predict/opening, "Prior knowledge" second item (inquiry.json prior) — renders as "The unit of energy is the joule" followed by "chapter Energy transformations and the joule), and 1 kWh = 3.6 MJ (chapter Power", all italic: unbalanced parentheses, the kWh fact swallowed into the chapter name — the student cannot tell which chapter gives what, and it looks broken — split into two prior items: "The unit of energy is the joule (chapter *Energy transformations and the joule*)" and "$1\,\text{kWh} = 3.6\,\text{MJ}$ (chapter *Power*)"; the renderer (scripts/inquiry.py prior_html) reads only one trailing chapter reference per item.

## Polish
- none

## Checked
- Own 390 px captures of the built preview/en page (packet captures stale), every details and feedback opened: Prior-knowledge second item; calculation check 5 with all hints and solution open (changed hint).
- The changed hint renders cleanly; no overflow, no KaTeX errors.

## Scores
illustrations 5 · typography 4 · Finnish 4 · accessibility 4
