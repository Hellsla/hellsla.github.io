VERDICT: FAIL
CONTENT-HASH: 119171d261680915

## Blocking
- example-names.json ("en" block) — ke1-5 has no English name, so the English Examples box reads "Example 1: Neljä ainetta ja kaksi käyrää" (captures #17, #30); inquiry.example_name falls back to Finnish. Fix: add `"ke1-5": "Four substances and two curves"` under "en". This does not change the content hash.

## Polish
- content/en/KE1/ke1-5/inquiry.json `prior` — "chapter *The structure of the atom and the electron shell model*", but the English chapter is titled "Atomic structure and the electron shell model". Fix: use that title.
- assets/sims/ke1/ke1-5/sim.js:59 (`fmt`) — the English simulation shows decimal commas ("3,0 g", "10,0 °C"), while the text says "3.0 g". Fix: format by page language (shared pattern, also in FY2 sims).

## Checked
- English reads naturally in lesson.md, inquiry.json and exit-ticket.json; terms are consistent.
- The translation teaches the same: predictions, experiments, feedback, worked-example stages, checks and safety text.
- Figure labels and descriptions are in English in the captures viewed.
- Contact sheets 1–4 and 6 (390 and 1280 px): no clipping seen; the only Finnish found is the example name.
- The Finnish design was not re-judged.
