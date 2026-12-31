VERDICT: PASS
CONTENT-HASH: 7fcabc96dd52f31c

## Blocking

## Polish
- lesson.md:263 (same idea inquiry.json:127) — "hyppääjä vain hidastuu videokuvaajaan nähden" is loose: in the camera operator's frame the jumper really does move up — e.g. "hyppääjä jää videokuvaajasta ylöspäin, koska hän hidastuu ja kuvaaja ei".
- lesson.md:27 and 130 (figures.py `_phase`, `_rise`) — the descriptions say "mittakaavassa", but only the forces are to scale: the acceleration arrows are 22 + 40a/g and 26 + 2.4a long, so half the acceleration is drawn as about 2/3 — write "voimat mittakaavassa", as the figure "varjo" does.
- assets/sims/fy4/fy4-14/sim.js `vArrow` — head down with the canopy opening, the acceleration arrow stops at 40.6 m/s² on a wide screen while a is 51 m/s² and more, with no break mark; howto explains the cut only for force arrows — add the same mark, or a word in howto. The readout is right.
- glossary.json "väliaineen vastus" — "väliaineen suhteen liikkuvaa nopeutta vastaan": a velocity does not move — "väliaineen suhteen olevaa nopeutta vastaan", as in the summary.

## Checked
- Own RK4 integration: 47.6 / 54.9 / 61.4 m/s belly down, 88.6 m/s head down (80 kg), 5.1 m/s under the canopy; equal to lesson-answers.py and the texts.
- Largest F_v at 80 kg 3.92 kN = 5.0 G; 4.6–5.3 G belly down and 8.0–9.1 G head down over all masses: "noin viisi" and "noin yhdeksän" hold.
- Simulation run in the browser for every experiment setup: simState vT, G, Fv and FvMax give the stated values; v stays positive throughout; locked parameters isolate the varied one.
- Worked example: G = 833.85 N, a = −18.4 m/s² (up), F_v/G = 2.88; symbolic first, sign and check right.
- siirto 303.9 N and check-2 627.8 N, with all mistake values and the "yhdeksäsosa" check (8.9).
- Figure vt: 36.8 and 40.7 m/s at 5 s, 46.1 and 56.6 m/s at 10 s, 49 m/s without resistance.
- Force diagrams: directions, application points, names and net force right; each wrong option has one error; no velocity or acceleration drawn as a force.
- Choices: exactly one correct each; feedback names the right mechanism.
- Conditions stated: still air, start at rest relative to the air, constant density, buoyancy neglected; F_v = kv² kept as the simulation's model.
- Theory, summary, model answers and exit ticket agree.
