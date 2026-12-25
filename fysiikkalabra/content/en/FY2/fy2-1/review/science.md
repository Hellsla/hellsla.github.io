VERDICT: PASS
CONTENT-HASH: 7e6c547f9810877a

## Blocking
(none)

## Polish
- inquiry.json:375 (`virhe`, correct option) — "The thermal energy is equal to the original kinetic energy of the car": it is the increase that equals it — "The thermal energy has increased by as much as the kinetic energy decreased" (C).
- inquiry.json:388 (`virhe`, chemical-energy option) — "No chemical reactions take place in ordinary friction brakes" is too absolute — say that the kinetic energy is not stored as chemical energy (C).
- exit-ticket.json:3 — a toy car with 1.2 kJ of kinetic energy is unrealistic (1 kg would go about 49 m/s) — use joules, or an electric scooter.
- lessons/FY2/fy2-1/sim-spec.md — "Sininen = potentiaalienergia" is out of date — "Vihreä".
- simulation readout and sliders (review/shots/fy2-1-sim-390.png) — decimal comma ("t = 0,0 s") while the text writes "2.0 m" — use the decimal point in English.

## Checked
- Round 2 Blocking item fixed: `howto` names E_p green, as do the bar, chart, legend, sim note, `pred-2` feedback and figure `sailyminen`.
- Full review: lesson text, inquiry, exit ticket, lesson-answers.py, sim-spec.md, sim.js and its texts in this language.
- Half-pipe motion integrated with my own scheme (speed along the track, 20 µs step): free 63/918, 862/119, 424/557 J; small friction mechanical 469 and 143 J, thermal 512 and 838 J; sum 981 J.
- sim.js run live in Chromium (bare page, without the lesson page around it): simState gives the same values at both experiments' settings.
- Open task: 337, 512 and 613 J after 8 s; 69, 52 and 42 %; distance ratio 1.8; the live sim agrees.
- Recomputed: 120 J, 0.29 J, 335 kJ, 2380 J, 3.8 kJ and every mistake value.
- Experiments vary only t; friction and h0 are locked; the measured keys exist in simState.
- Each choice item has exactly one correct option, and the distractors are wrong.
- Figure `sailyminen` is to scale (0.16 px/J); the option bars agree with their texts.
- Conservation is stated for an isolated system; heat and thermal energy are kept apart; no E_k or E_p expression.
