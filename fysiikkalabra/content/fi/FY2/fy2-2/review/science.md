VERDICT: PASS
CONTENT-HASH: fd221b7aa606b81c

## Blocking

## Polish
- inquiry.json, `virhe`, third option's feedback — "$\text{kJ} = 1000\,\text{J}$" lacks the number — write $1\,\text{kJ} = 1000\,\text{J}$.
- inquiry.json, `johtopaatos`, model answer — "muuttuu joka vaiheessa toiseen muotoon" does not fit the chain table, where the grid stage is electricity in and electricity out — e.g. "muuttuu ketjussa muodosta toiseen".
- sim.js, `btnUp` / `btnDown` — the view snaps to a whole power: from the starting view 10^7,5 J the first ▲ goes to 10^9 J (1,5 powers) and the first ▼ to 10^7 J (0,5), while `howto` says one press is one power of ten — use `Math.floor(L) + 1` and `Math.ceil(L) - 1`, or say that a press moves to a rung.
- sim.js, `uraani` — the source text's factors give 3,2 · 10^-11 · 2,6 · 10^24 ≈ 8,3 · 10^13 J, the sim shows 8,2 · 10^13 J (right with unrounded data) — give the source data with one more digit.

## Checked
- Round 1's blocking item (lesson.md, comparing by one division) is fixed: the condition is now "samassa yksikössä", and 32 MJ : 10 MJ ≈ 3 is right.
- All lesson, inquiry and exit-ticket numbers recomputed in one script: 340, 380, 160, 3,2, 1800, 600, 66, 51, 7,3, 100 and 2800 are right; lesson-answers.py agrees where it has the number.
- Prediction 2: 1361 W/m² over the Earth's cross-section for 3600 s gives 6,25 · 10^20 J against 620 EJ a year; a thousand years is about 41 days of sunlight.
- Simulation run in the browser: all 28 objects selected, E_J, E_MJ and E_EJ consistent; magnitudes checked against the stated source data or known values; no page errors.
- koe-1 and koe-2: the options give 10 and 32 MJ, 620 and 620 EJ; the captures show the right initial objects.
- Choice items: exactly one right option each; distractors, feedback, numeric mistakes and hints right.
- Figures: 200 : 600 kJ arrow widths to scale; the log axis positions of all five points agree with their energies.
- Worked example: symbolic first, precision from the least precise datum, a real check.
- Scope: no FY3 or FY4 expressions; "lämpöenergia" used as FY2 allows; model values and estimates named as such.
