VERDICT: PASS
CONTENT-HASH: 997b517148556dff
SCOPE: delta added-exercise from e71142d3db2d7718 base 16be6589b711

## Blocking

## Polish
- content/en/FY2/fy2-7/exercises/solutions.md:393–413 (fy2-7-L2-11) — the step labels are Finnish (Kysytty, Periaate, Mallivastaus, Oletukset, Muunnos, Kaava symbolein, Arvio päässä, Tarkempi lasku, Vastaus, Järkevyys) in the English set. — Use the English labels the other solutions use (Asked, Principle, …, Reasonableness); check that the solution checker still finds every step (language, not physics).
- solutions.md:413 — "so a year takes tens of gigajoules": the result is 16 GJ (range 7.9–28 GJ). — "about ten gigajoules" or "some tens of gigajoules at most" (C).

## Checked
- Hash 997b517148556dff at the start and the end. Delta judged: fy2-7-L2-11 only.
- Recomputed with E = Pt: 0.25 / 0.5 / 0.9 kW × 8760 h × 3.6e6 J/kWh = 7.9e9 / 1.58e10 / 2.84e10 J, all 10^10 J (2.84 < 3); agrees with answers.py and the key.
- Distractors: 3600 J/kWh 1.6e7 J → 10^7; one month 365 kWh = 1.3e9 J → 10^9; 5 kW 1.6e11 J → 10^11. Feedback correct; exactly one option correct.
- Reasons: 0.5 kW × 3.2e7 s = 1.6e7 kJ; peak vs mean power argument correct; 1 Wh = 3600 J. Exactly one correct reason.
- Condition "E = Pt with the mean power" stated in task and Principle. 0.5 kW mean (4380 kWh a year) is realistic for a flat without electric heating.
- Solution complete; inside FY2 (P = E/t, kWh).
