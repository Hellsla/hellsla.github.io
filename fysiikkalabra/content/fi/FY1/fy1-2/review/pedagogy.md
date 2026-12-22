VERDICT: FAIL
CONTENT-HASH: 500d8d9a6afc7245

## Blocking
- content/fi/FY1/fy1-2/inquiry.json:172 (koe-2) — On a phone (390 px, preview DOM) only Koe 1 is in view. Koe 2, the only evidence that reveals Ennuste 1, sits in the closed "Lisää tutkittavaa" box with Johtopäätös. The student commits to Ennuste 1, the one prediction shown, is told feedback comes after the measurements, and finds only Koe 1, which says "Testaa ennuste 2" (a prediction still inside the closed "Lisää ennusteita"). The default path never tests the visible prediction. At 1280 px Koe 2 is shown only because the layout promotes it beside the simulation. — Add `"core": true` to koe-2, so it stays in view at every width. Alternatively, swap the order of the predictions and experiments so that the visible pair matches.

## Polish
- inquiry.json:124 (koe-1) — "täsmälleen $n = 8{,}00$" is fiddly on a phone (about 180 px slider, step 0,01). Allow "noin $n = 8$" ($7{,}95$–$8{,}05$), since the tenfold pattern still shows.
- inquiry.json:332 (siirto) — the unit $\text{a}$ is used without saying it means a year. Write "Käytä arvoja $1\,\text{a}$ (vuosi) $= 3{,}156\cdot10^{7}\,\text{s}$ …".
- inquiry.json (ennuste-2) — the answer follows almost directly from the prompt (largest unit, smallest number), so there is little to argue about. Asking how many times larger the number of seconds is than the number of AU would be stronger.
- inquiry.json:15 (hook) — "heliopaussin" and "tähtienvälisessä avaruudessa" arrive together; splitting that sentence would help a first-time reader.

## Checked
- The opening question is answered by conversion and $t = s/c$. The goals (units, prefixes, significant figures, conversions) are covered, with nothing beyond FY1.
- Preview: $n = 7, 8, 9$ give about 33, 334 and 3340 s; 1.1.2026 gives 142,2 AU and 19,7 h. Both experiments can refute their predictions.
- Koe 1 locks the date and Koe 2 varies only the date. Model values are labelled as such.
- Simulation at 390 and 1280 px is legible, with usage, assumptions and calculation in closed boxes. The true-scale picture serves the lesson.
- The worked example has seven stages, solves symbolically first and ends with a reasonableness check.
- Figures sit beside or under their paragraphs and are legible at 390 px.
- Checks use misconception distractors, hints are progressive, and explain criteria are observable.
- The exit ticket tests quantity, unit and prefix conversion.
- Finnish and glossary terms: no case or term errors found.
