VERDICT: PASS
CONTENT-HASH: 4cd26499c32563ad

## Blocking

## Polish
- inquiry.json:380 (Etsi virhe, right option's feedback) — "30,8 km/s on lähes nelinkertainen": 30,80 / 7,66 = 4,02 — "noin nelinkertainen".
- lesson.md:35 — "osuu Maahan, jos nopeus on paljon liian pieni": from 400 km about 1,6 % too slow already hits the Earth — "selvästi liian pieni".
- lesson.md:149 — the bold definition of weightlessness adds "samalla kiihtyvyydellä kuin ympäristönsä", which does not fit the section's own example of a jump — end the definition at "kappaleeseen vaikuttaa vain gravitaatio".
- lesson.md:218 (figure iss-voimat) — the body is labelled ISS, but the text alternative says "satelliittiin" — "avaruusasemaan ISS vaikuttaa vain Maan gravitaatiovoima".

## Checked
- New force diagram iss-voimat (generator code and a render): one force, F from the body's centre towards the Earth's centre; v along the tangent and aₙ towards the centre are thin arrows beside the body in their own colours; the positive direction agrees with γMm/r² = mv²/r. No scale is claimed; drag is excluded in the task text.
- Figures orbit, cannon, paino and malli looked at: directions right; in paino the orbit's F is about 12 % shorter, N only on the ground.
- Worked example recomputed: v = 7659,7 m/s, T = 5570,6 s; surface orbit 7,9 km/s.
- Koe 1 by the energy equation: 7,00 crashes; 7,60 → 155 km; 7,67 → 396 km; 7,70 → 503 km; 7,75 → 686 km; 8,00 → 1700 km. All feedback agrees.
- Numeric items: GPS 3,874 km/s, Hubble 544 km, Mars 6,43 · 10²³ kg (mistake 6,89), error item 30,8 km/s.
- Geostationary height 35 786 km, g at the ISS 8,64 m/s², Moon model 1,018 km/s.
- Simulation code: velocity Verlet with a = −γMr̄/r³; mass changes F, not the path; limits stated.
- Every choice item has exactly one right option; experiments isolate v and m.
- Hash the same at the start and the end.
