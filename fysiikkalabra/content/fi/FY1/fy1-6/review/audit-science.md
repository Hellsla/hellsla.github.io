VERDICT: FAIL
CONTENT-HASH: 11c4352422dbff65

## Blocking
- exit-ticket.json:3–4 — **B, Major**: asks how many times faster the stone would be on Earth after 3,0 s and answers with $v = g\,t$ (29 m/s, ratio 6,06), but neither question nor answer says that air resistance is ignored. The lesson itself says $v = g\,t$ holds only then (lesson.md, Kaava and Tiivistelmä). In air a 0,1–2 kg stone reaches about 26–28 m/s, a ratio of about 5,4–5,8, so three figures are not justified without the condition. — Add to the question "kun ilmanvastusta ei oteta huomioon" (at "Maassa samassa ajassa").

## Polish
- inquiry.json:359 — Minor: "Kokeiden 1 ja 2 luvut ovat simulaation mallin arvoja" can be read as if experiment 3's were not. — "Kaikki luvut ovat simulaation mallin arvoja. Kokeet 1 ja 2 toistavat kaavan…"
- lesson.md:55, 60, 188; inquiry.json:552 — Minor (C): "suuri pinta ja pieni massa"; what matters is the area relative to the mass. — "massaansa nähden suuri pinta".
- inquiry.json:321 — Minor: the solution calls the steel ball's fall "vapaa pudotus", but the data text does not say why. — Add "Ilmanvastus on näin lyhyessä pudotuksessa merkityksetön."

## Checked
- Packet read in full with Read: lines 1–300, 297–666, 667–996, 997–1311 (end).
- Every inquiry, example, exit-ticket and pysahdy number recomputed with own formulas; all agree under the lesson's model.
- Example data: least-squares slope through the origin 9,78 m/s², largest deviation 0,04 m/s; the drawn line's slope is 9,81; labelled simulated.
- Simulation: own numerical integration of dv/dt = g − (K/m)v² gives 10,5; 27,5 and 37,5 m/s at 4,0 s for 0,1; 1,0 and 10 kg, equal to the sim's formula and the texts; limits stated (buoyancy, wind, spin).
- Experiments 1–3: initial state, locked and varied parameters isolate t or m_B; the measured keys exist in simState (code read; the sim not run by me).
- Choice items: exactly one correct option each; the distractors' feedback is right.
- Figures 1, 3, 4, 5 and options 13–16 seen: distances 4,9; 19,6; 44,1 m, arrows proportional to v, slope triangle 19,6/2,0.
- Definitions, scope and mass-independence stated with their condition.

## Scores
- 1 Physics and mathematical correctness: **3** — one unstated condition (B) in the exit ticket; nothing taught wrong.
- 6 Experimental reasoning (physics): **4** — variables controlled, model values and simulated data labelled, slope uncertainty estimated; the data's negligible-air assumption is unsaid.
