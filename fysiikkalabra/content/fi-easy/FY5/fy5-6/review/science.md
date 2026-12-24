VERDICT: PASS
CONTENT-HASH: 148a2ed8e1720428

## Blocking
None.

## Polish
- inquiry.json:153 (howto) — "radan ylimmästä kohdasta" holds only below the circular speed; above it the launch point is the lowest — "kuvan yläreunasta" or similar.
- lesson.md (Kiertoaika ja radan säde, pysähdy) — 3,0 km/s with a period of 4,0 h (r about 6900 km) cannot be an Earth satellite, and no central body is named — name another body or change the numbers.
- lesson.md (Geostationaarinen rata) — the period fixes the radius only around one and the same central body — add "saman keskuskappaleen ympäri".
- lesson.md (Painottomuus, bold definition) — "putoaa samalla kiihtyvyydellä kuin ympäristönsä" does not fit the section's own example of a jump — end at "Siihen vaikuttaa vain gravitaatio".
- lesson.md (figure iss-voimat) — the body is labelled ISS, the text alternative says "satelliittiin" — "avaruusasemaan ISS".

## Checked
- New force diagram iss-voimat (code, labels and text alternative of this language): one force, F from the body's centre towards the Earth's centre; v tangential and aₙ towards the centre beside the body; the positive direction agrees with γMm/r² = mv²/r; the task excludes drag.
- Worked example recomputed: v = 7659,7 m/s, T = 5570,6 s; surface orbit 7,9 km/s.
- Experiment 1 by the energy equation: 7,00 hits the Earth; 7,60 → 155/400 km; 7,67 → 396/400; 7,70 → 400/503; 7,75 → 400/686; 8,00 → 400/1700. All feedback agrees.
- Experiment 2: 8,69 N, 8,69 kN, 3,65 MN, T 92,4 min; only m varies.
- Numeric items: GPS 3,874 km/s, Hubble 544 km, Mars 6,43 · 10²³ kg (mistake 6,89), error item 30,8 km/s.
- Text: 8,64 m/s², 88 %, 605 N, geostationary altitude 35 786 km, Moon 1,023 and 1,018 km/s.
- Every choice item has exactly one right option; inquiry.json's numbers equal the standard Finnish ones in a script comparison.
- The shorter sentences keep the conditions: drag ignored, orbit nearly a circle, central body much more massive.
- Simulation code (shared with the Finnish page) implements a = −γMr̄/r³; limits stated.
- Hash the same at the start and the end.
