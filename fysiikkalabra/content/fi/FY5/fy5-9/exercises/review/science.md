VERDICT: PASS
CONTENT-HASH: 3e3b8b58ac595fa6

## Blocking

## Polish
- exercises.json:5 (L1-03, 20) — the feedback names "kulmataajuus", a quantity the brief does not teach and the FY5 scope avoids for circular motion. The physics is right (√(k/m) = 20 1/s), but the name tells the student nothing — "Tästä puuttuu vielä tekijä. Taajuus kertoo, montako värähdystä tapahtuu sekunnissa."
- exercises.json:58 (L2-09, 0,075) — 0,075 m/s is A/T, i.e. the factor 2π is missing. It is not the result of assuming uniform motion, which gives 4A/T = 0,30 m/s. Both sentences are true, but the diagnosis misses the error — "Tarkista suurimman nopeuden lauseke: kaikki tekijät eivät ole mukana."
- exercises.json:7 (L1-05) — "punnuksen reittiä", but the task has a "kappale" — "kappaleen reittiä".

## Checked
- Scope narrowed by the coordinator: only the added `mistakes` hints (diff against origin/claude/5d-fy5) were judged. Any other change in the packet's diff was not reviewed here.
- One script recomputed every right answer and wrong value from the task data. All match, every wrong value is at least 10 % from the answer (beyond tolerance and the 5 % "Lähellä" band), and no two wrong values in a task overlap.
- Wrong values: missing 2π, missing root, √(k/m) = 20 1/s, period for frequency, Earth's g on Mars 2,006 s, missing ½, 2A for A, gT/2π = 2,342 m, total mass 1,2 kg, T ∝ m, inverted and unrooted g ratios, v_max = 2 m/s, x√(k/m) = 1 m/s, passenger's mass alone 0,3475 s.
- Figure kuvaaja-k: A = 3,0 cm, T = 0,40 s.
- No hint gives the answer.
- Hash 3e3b8b58ac595fa6 at the start and the end.
