VERDICT: PASS
CONTENT-HASH: d547235d91688218

## Blocking
None.

## Polish
- inquiry.json:123 — "lasi olisi kuumin kohta": if the heat came from the coil through the glass, the coil would be the hottest part — write "lasi olisi kattilaa kuumempi ja lämpenisi myös kattilan vierestä".
- inquiry.json:317 — "Lisäys on tätä 100 % pienempi" literally means zero; the difference of two percentages is meant — write "100 prosenttiyksikköä pienempi".
- lessons/FY7/fy7-16/figures.py `hob` — the field-line loops are centred outside the winding (x = 182, the turns lie at 196–274), so the innermost loop goes round only part of the turns. Schematic, not to scale — at the next redraw centre the loops on the turns.
- lesson.md:18 — "vihreä kolmio näyttää kentän suunnan käämin keskellä": the triangle is only in the right panel (z = 20 mm) — say "oikeanpuoleisessa kuvassa".

## Checked
- Simulation flux recomputed with my own numerical Neumann integral: e0 at R1 = 20 mm, z = 3/10/20/30 mm is 4.404/1.957/0.869/0.445 V; at z = 20 mm, R1 = 10/20/30/35/40 mm it is 0.285/0.869/1.211/1.247/1.229 V. All match the text and feedback.
- Preview run in the browser at nine settings: simState gives the same values, and 6 lines through the receiver at 3 mm, 1 at 20 mm; line flux error below 1e-8.
- Sim picture: × and • agree with the upward field in the middle; to scale; open receiver, constant current, no ferrite stated in the model box.
- Experiments 1 and 2 each lock the other parameter; the share question (19.74 %) and its mistakes are right; about 49 % is left at 9 mm; at 3 mm the 20 mm coil is the best of the slider's sizes.
- Fibre: 16.7 km halving, 1.58 % after 100 km, 13 % after 50 km, 4.9 µs/km, worked example 50 µW, check 25.1 %, graph end points 35 % and 16 %.
- Transfer task 0.775 mT, its three mistakes and the comparison with the Earth's field (15 times).
- Charging data: 47.3 %, 80 % and 32.1 % recomputed from the table; the lesson limits the result to the devices compared.
- Hob: eddy currents, thin layer in steel, aluminium, glass; ferromagnetism given as a design condition, not a law.
- Each choice task has exactly one correct option; exit ticket, summary and model answers agree with the theory.
