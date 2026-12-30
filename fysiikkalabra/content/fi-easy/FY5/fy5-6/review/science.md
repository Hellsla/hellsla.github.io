VERDICT: PASS
CONTENT-HASH: fb35ef888a7e1283

## Blocking
None.

## Polish
- lesson.md:138 (pysähdy) — 3,0 km/s and 4,0 h give r ≈ 6900 km, impossible round the Earth (7,6 km/s there), and no central body is named — name another body or change the numbers.
- inquiry.json:153 (howto) — "radan ylimmästä kohdasta" holds only below the circular speed; above it the launch point is the nearest one — "kuvan yläreunasta".
- inquiry.json:452 (tarkistus-1, third option) — "Heikompi voima jaksaa kääntää … vain hitaammin liikkuvan kappaleen" is incomplete: a larger circle also needs less force at the same speed — say that gravitation weakens faster (1/r²) than the needed mv²/r.
- inquiry.json:154 (model box) — the Earth is drawn too large in other very wide views too (at least 7 px in sim.js) — "Hyvin laajassa näkymässä, esimerkiksi Kuun etäisyydellä".
- lesson.md:149 — "putoaa samalla kiihtyvyydellä kuin ympäristönsä" does not fit the section's own example of a jump — end at "Siihen vaikuttaa vain gravitaatio".

## Checked
- Full review: lesson.md, inquiry.json, exit-ticket.json, key concepts, sim.js. Hash the same at the start and the end.
- Script comparison with the Finnish version (hash 4e5516febf4f3a99, science PASS): every number and formula in the lesson and inquiry.json is the same; the lesson figures' code is identical.
- Recomputed: ISS 7659,7 m/s, 5570,6 s, 8,64 m/s² (88 %), 605/687 N; geostationary 35 786 km; Moon 1,023 and 1,018 km/s; distance ranges 3 %, 11 %, 60-fold.
- Numeric tasks: GPS 3,874 km/s (232; 2,95), Hubble 544 km (6915), Mars 6,43 · 10²³ kg (6,89).
- Koe 1 by the energy equation and by running the sim on the Finnish slide page (same sim.js): 7,00 crashes; 7,60 → 155 km; 7,67 → 396; 7,70 → 503; 7,75 → 686; 8,00 → 1700 km.
- Koe 2 run for 1 kg and 420 000 kg: same path, 92,4 min; 8,69 N and 3,65 MN.
- Changed code right: no highest altitude when the view cuts the path; F/m with five decimals (0,00270 m/s² at the Moon).
- Figures viewed: orbit, cannon, vr, paino, radat, iss-voimat; one force towards the Earth's centre, v and a beside the body. Option figures and malli were not rendered.
- The shorter sentences keep the model's conditions; no ω, Kepler's laws or potential energy.
- One correct option in each choice; feedback right except as noted.
