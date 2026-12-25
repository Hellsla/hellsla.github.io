VERDICT: PASS
CONTENT-HASH: 6c72988fef398fe8

## Blocking

## Polish
- inquiry.json:117 — calc says the fast piston is 'noin $3{,}5$ kertaa hitaammin', the conclusion's model answer (line 228) 'noin neljäsosalla' of the particle speed. Both are fair roundings (measured ratio 3.6 at the start, 4.0 averaged over the stroke), but they read as two values — 'noin $4$ kertaa hitaammin' in calc.
- inquiry.json:117 — calc: C in ΔT = W/C is still not named — name it (0.359 J/K).

## Checked
- Delta judged: pred-2 option now names the hits; its feedback (more hits, smaller gain per hit) is right.
- Fire piston: the outside air's work is now excluded in both the task and the solution's given data; 75 N · 0.080 m − 0.60 J = 5.4 J, mistakes 6.6 and 599.4 unchanged.
- check-c2 feedback: temperature as mean kinetic energy is now limited to a gas, as in the theory.
- koe-2 question: only the wording about the conducting walls changed; the described state (293 K) is right.
- sim.js run in Node (p5 stubbed): insulated slow W 13.1 J, ΔT 36.6 K; fast 19.1 J, 53.1 K; conducting slow after settling W 12.4 J, Q −12.4 J, 293 K, 1.33 p0. Quoted values agree.
- Mean particle speed / piston speed: slow 54.5 at the start, 56.2 over the stroke; fast 3.63 and 3.98; rms at the start 60 and 4.0.
- Every number in inquiry.json and exit-ticket.json equals the Finnish one (script).
- Hash the same at the start and the end.
