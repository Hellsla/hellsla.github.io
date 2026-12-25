VERDICT: FAIL
CONTENT-HASH: b80816adbd22f49a

## Blocking
- inquiry.json:120 (`simulaatio`, `howto`) — **A**, internal consistency: "The blue part of the bar is $E_\text{p}$", but the simulation draws potential energy green (sim.js `COL.p` = 43,138,62; bar, chart, legend and the note under the sim), and the feedback of `pred-2` (line 102) and the figure `sailyminen` also say or show green. No blue segment exists, so the student cannot identify E_p from the instructions — write "the green part".

## Polish
- inquiry.json:375 (`virhe`, correct option) — "The thermal energy is equal to the original kinetic energy of the car": it is the increase that equals it — "The thermal energy has increased by as much as …" (C).
- inquiry.json:388 (`virhe`, chemical-energy option) — "No chemical reactions take place in ordinary friction brakes" is too absolute (hot pads do react a little) — say that the kinetic energy is not stored as chemical energy (C).
- exit-ticket.json:3 — a toy car with 1.2 kJ of kinetic energy is unrealistic (1 kg would go about 49 m/s) — use joules, or an electric scooter.
- lessons/FY2/fy2-1/sim-spec.md — "Sininen = potentiaalienergia" is also out of date — "Vihreä".

## Checked
- Full review: lesson text, inquiry, exit ticket, lesson-answers.py, sim-spec.md, sim.js and the simulation texts.
- Half-pipe motion integrated with my own scheme (speed along the track, 20 µs step): free 63/918, 862/119, 424/557 J; small friction mechanical 469 and 143 J, thermal 512 and 838 J; sum 981 J.
- Open task: 337, 512 and 613 J at 1, 2 and 3 m after 8 s; 69, 52 and 42 %; distance ratio 1.8. All agree.
- Recomputed: 120 J, 0.29 J, 335 kJ, 2380 J, 3.8 kJ and every mistake value.
- Experiments vary only t; friction and h0 are locked; the measured keys exist in simState.
- Each choice item has exactly one correct option, and the distractors are wrong.
- Figure `sailyminen` is to scale (0.16 px/J); the option bars agree with their texts (390 px captures seen).
- Conservation is stated for an isolated system; heat and thermal energy are kept apart; no E_k or E_p expression.
- Simulation captures at 390 px seen; not operated live.
