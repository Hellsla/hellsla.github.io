VERDICT: PASS
CONTENT-HASH: 558dfe0b3b57598e

## Blocking

## Polish
- lesson.md:55 — "same direction as the original field" holds inside the loop, as step 2 says — add "silmukan sisällä" (C).
- lesson.md:99 — braking "the more strongly, the greater the speed" holds below the critical speed, which a fast train's brake can exceed; right for the lesson's cases — optionally add "tavallisilla vauhdeilla" (C).
- inquiry.json:302 — 8.8 m/s² is the average over the distance; with $F \propto v$ it is larger at 25 m/s — add "keskimäärin" (C).
- inquiry.json:103 — only magnet drops are kept, not the steel object's (sim.js `finish`) — "viimeisin magneetin pudotus", as in the Finnish text.
- inquiry.json:269 — "loittooko" is a misspelling — "loittoneeko".

## Checked
- New subsection, recomputed with vectors: flux into the page grows; induced field out of the page inside the loop; anticlockwise current, upwards in the rod (right side of the loop); force on the rod to the left, against the motion. All stated correctly.
- Right-hand rule: step 3 matches the coil rule of fy7-3 (fingers with the current, thumb along the field inside); the force agrees with the open-hand rule of fy7-4, and the text names the right chapter for each.
- Agreement with fy7-5: same rod, rails and field; its figure's positive upper end gives the same upward current in the rod.
- Ring, tube and core pictures: ×/•, field, velocity and force arrows agree with Lenz's law, the alt texts, the misconception, check-1, virhe and the exit ticket.
- Sim change: the slit tube draws small wall loops whose width grows with the force; howto says so. Model and simState are unchanged.
- Sim values, Euler integration against simState on this page's preview: plastic 0.452 s, 4.43 m/s; Al 4.24 s, 195.6 mJ; Cu 6.68 s, 196.0 mJ; slit 0.819 s, 173.9 mJ; steel free fall.
- Worked example 0.15 m/s, 0.29402 J → 0.29 J, share 0.096 %, 0.0025 K; pysähdy 0.059 W; energy figure to scale.
- siirto 21 kN (mistakes 25, 9, 42), 8.75 m/s², 630 kJ; tarkistus-2 42.4 → 42 mW (mistakes 4.32, 0.518).
- Each choice item has exactly one correct option and its feedback is right; koe-1 and koe-2 lock the object and vary the tube.
- Mechanisms, energy wording and FY7 scope (no self-induction) hold; the air-resistance condition is now stated with the energy formula.
