VERDICT: FAIL
CONTENT-HASH: 65b058e41624781e

## Blocking
- [Major] Pohjatiedot, second item (inquiry.json prior) — renders as "Energian yksikkö on joule" followed by "luku Energian muuntuminen ja yksikkö joule), ja 1 kWh = 3,6 MJ (luku Teho", all italic: unbalanced parentheses, the kWh fact swallowed into the chapter name — the student cannot tell which chapter gives what, and it looks broken — split into two prior items: "Energian yksikkö on joule (luku *Energian muuntuminen ja yksikkö joule*)" and "$1\,\text{kWh} = 3{,}6\,\text{MJ}$ (luku *Teho*)" (content/fi has the same line); the renderer (scripts/inquiry.py prior_html) reads only one trailing chapter reference per item.

## Polish
- none

## Checked
- Own 390 px captures of the built preview/fi-easy page (packet captures stale), every details and feedback opened: Prior-knowledge second item; calculation check 5 with all hints and solution open (changed hint).
- The changed hint renders cleanly; no overflow, no KaTeX errors.

## Scores
illustrations 5 · typography 4 · Finnish 4 · accessibility 4
