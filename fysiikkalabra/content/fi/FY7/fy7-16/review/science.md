VERDICT: PASS
CONTENT-HASH: ed69ab731eb533e7

## Blocking
None.

## Polish
- inquiry.json:175 (howto) — B-tyyppinen tarkennus: 30 mm:n päässä (koe 1) ja säteellä 10 mm (koe 2) yhtään viivaa ei kulje vastaanottimen läpi, vaikka e₀ on 0,445 V ja 0,285 V. NYT: "joten vastaanottimen läpi kulkevien viivojen määrä kertoo vuon suuruuden." -> UUSI: "joten vastaanottimen läpi kulkevien viivojen määrä kertoo vuon suuruuden likimain. Jos yhtään viivaa ei kulje läpi, vuo on pieni mutta ei nolla."
- inquiry.json:63 — sama palaute sanoo puolet hävinneen jo 9 mm:ssä, alle puolessa säteestä. NYT: "Kenttä heikkenee jyrkästi, kun etäisyys tulee käämin säteen suuruiseksi." -> UUSI: "Vuo vastaanottimen läpi pienenee jyrkästi jo käämin sädettä pienemmillä etäisyyksillä."
- inquiry.json:321 — NYT: "Lisäys verrataan" -> UUSI: "Lisäystä verrataan" (kieli).
- exit-ticket.json:8 — NYT: "ja kaksi kertaa kymmenesosaan on sadasosa." -> UUSI: "ja kymmenesosan kymmenesosa on sadasosa."
- lesson.md:198 — teorian mukaan lasi lämpenee kattilasta. NYT: "eikä sähköä johtamaton lasi lainkaan." -> UUSI: "eikä sähköä johtamaton lasi kuumene itsestään lainkaan."

## Checked
- Read in full: lesson.md, inquiry.json, exit-ticket.json, lesson-answers.py, sim-spec.md, sim.js. Exercises not judged.
- Own Neumann integral (not the lesson's elliptic formula): Φ₀ 0.5006 µWb at 3 mm; e₀ 4.404 / 1.957 / 0.869 / 0.445 V at 3 / 10 / 20 / 30 mm; share 19.74 %; about half at 9 mm; R₁ 10–40 mm at 20 mm, largest near 35 mm. All agree.
- Sim run in the built page at eight settings: simState matches these values. Current ×/• and the field arrow agree by the right-hand rule.
- Recomputed: 47.3 % and 79.7 % (charging data); 16.7 km, 1.6 %, 13 %, 35 % and 16 % (fibre); 4.9 µs/km; example 0.0502 mW; siirto 0.775 mT; check 25.1 %; mistake values.
- Figure charger: six lines and one line through the receiver match the calculated flux (6.5 and 1.28 steps). Hob: eddy current opposite to the coil's, outer lines reach the base.
- Every choice item has exactly one correct option; koe-1 and koe-2 each vary one parameter.
- Models and limits stated: ferromagnetism not required in principle, A = aL for a uniform fibre, open receiver, no ferrite in the sim.
