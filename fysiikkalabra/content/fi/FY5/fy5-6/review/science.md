VERDICT: PASS
CONTENT-HASH: 4e5516febf4f3a99

## Blocking

## Polish
- inquiry.json:442 (tarkistus-1, third option's feedback) — "heikompi voima jaksaa kääntää vain hitaammin liikkuvaa kappaletta" is incomplete: a larger circle also needs less acceleration at the same speed; the speed falls because gravity weakens as 1/r², faster than the need v²/r — "gravitaatio heikkenee säteen kasvaessa nopeammin kuin ympyräliikkeen vaatima voima mv²/r samalla vauhdilla".
- inquiry.json:154 (model box) — the Earth is drawn larger than to scale also on other wide views, not only at the Moon's distance (sim.js keeps it at least 7 px; 35 786 km at 4,20 km/s would give 3,2 px) — "Hyvin laajassa näkymässä, esimerkiksi Kuun etäisyydellä, …".
- inquiry.json:380 (Etsi virhe, right option's feedback) — "lähes nelinkertainen": 30,80 / 7,66 = 4,02 — "noin nelinkertainen".
- lesson.md:35 — "osuu Maahan, jos nopeus on paljon liian pieni": from 400 km about 1,5 % too slow already hits the Earth in the model — "selvästi liian pieni".
- lesson.md:149 — the definition's "samalla kiihtyvyydellä kuin ympäristönsä" does not fit the section's own example of a jump — end it at "vaikuttaa vain gravitaatio".

## Checked
- One script, own formulas: worked example 7659,7 m/s, 5570,6 s; g at the ISS 8,64 m/s² (88 %); 605/687 N; geostationary height 35 786 km; Moon 1,023 and 1,018 km/s.
- Numeric tasks: GPS 3,874 km/s (mistakes 232 and 2,94), Hubble 544 km, Mars 6,43 · 10²³ kg (mistake 6,89).
- Koe 1 by vis-viva and by running the sim: 7,00 crashes; 7,60 → 155 km; 7,67 → 396 km; 7,70 → 503 km; 7,75 → 686 km; 8,00 → 1700 km. Every feedback agrees.
- Koe 2 run for all three masses: same path, 92,4 min; F = 8,69 N, 8,69 kN, 3,65 MN. Each experiment isolates its parameter.
- Simulation: velocity Verlet with a = −γMr̄/r³; the changed readout gives F/m three figures below 0,01 m/s²; 16 launches run over all five heights.
- Figures orbit, cannon, vr, paino, radat, iss-voimat, malli and the option figures: one force towards the Earth's centre, v and a beside the body, paino's F 12 % shorter in orbit.
- Every choice item has exactly one right option; distractor feedback is right except as noted above.
- Scope: no ω, Kepler's laws or potential energy; the circular model's conditions are stated.
- Hash the same at the start and the end.
