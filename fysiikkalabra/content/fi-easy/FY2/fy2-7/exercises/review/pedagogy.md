VERDICT: PASS
CONTENT-HASH: 34bcc1e191783a0b
SCOPE: delta added-exercise from fdb80f05d22b84c9 base 16be6589b711

## Blocking
- none

## Polish
- exercises.json fy2-7-L2-11 — the slot goal is energy transmission, but this task only practises E = Pt and kWh to J (fy2-3 content), with no transmission angle; add a part such as "Verkossa häviää 4 % ennen kuin sähkö tulee asuntoon; paljonko voimalan on tuotettava?" or accept it as review.
- solutions.md fy2-7-L2-11 — Oletukset has an unfinished phrase "pieni asunto yhdelle ... suuri perhe"; complete it, e.g. "pieni asunto yhdelle asukkaalle ... suuri perhe".
- exercises.json fy2-7-L2-11 — the 0,5 kW is stated as "noin" with no source; mark it as an example value ("esimerkkiarvo") per the FY2 data rule.

## Checked
- Recomputed: 0,5 kW · 8760 h = 4380 kWh = 1,58e10 J, so 10^10 J; extremes 7,9e9...2,8e10 J (factor under 3 stays 10^10).
- Distractors (3600 J, one month, 5 kW) match 1,6e7, 1,3e9, 1,6e11 J; the four reasons separate unit slips, peak vs mean power and kWh vs Wh.
- Level 2 fits (two conversions and a judgement). Finnish fine; hash same at start and end.
