VERDICT: PASS
CONTENT-HASH: 3c1856ae39f859db

## Blocking
None.

## Polish
- exit-ticket.json:4: dangling "substituting …, so". Use "First convert the power to kilowatts by substituting $1\,\text{W} = 10^{-3}\,\text{kW}$: $5.0\,\text{W} = …$".
- inquiry.json:473: the standby criterion is not asked. End the prompt "…give two ways to reduce consumption, one of them for a small device that is on for a long time."
- inquiry.json:457: mistake value 13.2 should be 13.3 (1200 : 90); it matches now only through the 2 % tolerance.

## Checked
- Read in full (en): lesson.md (prose in the audit packet, verified byte-identical to disk outside SVGs; SVG texts from disk), inquiry.json and exit-ticket.json (packet copy verified byte-identical), meta.json (disk), packet-pedagogy.md (--audit, full).
- Whole built en page at 390 and 1280 px (screenshots, closed state); figures, staged example step 1. Outside the lesson: phone self-rating chips show no names before a choice (shared CSS).
- Touch at 390 px: drags landed on 300, 1440, 900 min; arrow key 901; three measurements recorded.
- Reran test_inquiry.py (114 passed) and test_sims.py (pass).
- Prediction precedes evidence; Experiment 1 can refute it; one variable; lesson numbers spot-checked.
- Simulation decimal commas on the English page are allowed (EDITORIAL_QUALITY_STANDARD.md, teacher 2026-10-31).
- Not checked: exercise set, figures.py, sim physics code, opened solutions/feedback visually, other widths, answers scripts.
