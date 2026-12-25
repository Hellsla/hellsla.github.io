VERDICT: PASS
CONTENT-HASH: 00837d9187359c5c

## Blocking

## Polish
- lang/en.json, sims.fy6-3.selite — the colour legend is 19 words, so sim-embed.js folds it (limit 15) into a second closed box, "Assumptions of the model and explanation", above "Assumptions of the model"; the meaning of the purple dots and faint curve is hidden in English only — shorten to "Purple dots: current direction. Faint curve: the component's characteristic curve."
- inquiry.json Experiment 2 — two voltages are asked and the curve is to be compared with the resistor's line, but the curve appears only after three points and only for the chosen component — ask for three points and compare with Experiment 1.
- lesson.md Resistivity — "So its resistance is large, and it is the wire that gets hot" skips why — add "The same current flows in cord and wire, so most of the energy is transferred to the wire."
- inquiry.json sim `text` — "see what kind of characteristic curve the component gets" — "see what shape the component's characteristic curve has"; Experiments 1–3 "at at least" — "for at least".
- lesson.md photo — "incandescent bulb" — "filament lamp", the term used elsewhere.

## Checked
- English packet read (lines 1–770: lesson, inquiry, exit ticket, sim spec); check_lesson.py not run according to the packet, and I did not run it.
- English contact sheets 1–4 at three-quarter size, 5–8 at half size (5–8 not legible enough to judge text).
- Full size: simulation 390, Tutki 1280.
- Duplicate box traced to the word limit in templates/sim-embed.js.
- Not checked: exercises; simulation behaviour in a browser.
