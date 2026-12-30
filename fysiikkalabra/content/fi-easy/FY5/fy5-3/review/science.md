VERDICT: PASS
CONTENT-HASH: 0dc989c7d91637ef

## Blocking

## Polish
- lesson.md:43 and inquiry.json:357 — "Kiihtyvyys tarkoittaa nopeuden muutosta" stands alone here as a sentence and beside Δv̄, which is the change itself; the chapter's Pohjatiedot has it right — "Kiihtyvyys kertoo, kuinka nopeasti nopeus muuttuu. Nopeus muuttuu myös silloin, kun vain sen suunta muuttuu."
- inquiry.json:389 — three figures are justified by 125 mm only; 11 000 1/min read by the house rule has two — say how its zeros are read. 72 is accepted either way.
- sim.js (vectors2, label after the release) — `\Delta\overline{v} = 0` — the zero vector is `\overline{0}`.

## Checked
- Hash the same at start and end; whole lesson, inquiry, exit ticket and simulation code read.
- Script comparison with the Finnish version: no number, unit or figure label differs.
- Recomputed with own formulas: 28,90 m/s and 104 km/h; 9,42 m; 13,2 and 6,60 m/s; 29,89 km/s (4,76; 107 589; 29 886); 71,99 m/s (144; 4320); exit ticket 0,25 1/s, 4,0 s, 3,0.
- Simplified sentences keep the physics: uniform motion defined by equal distances in equal times; velocity along the tangent; net force inward; straight path after release by Newton's first law, friction and vertical forces named.
- Simulation run on the preview page at five settings: v = 2πr/T, f = 1/T, |Δv̄|/v = 0,518; after release α = 90°, v_irti = v, Δv̄ = 0.
- Changed simulation code: the velocity arrow's length is 11,04 px per m/s at every setting, so koe 2's comparison holds.
- The last test change only added an assertion (arrow to scale).
- Experiments 1–3 lock the other parameter and measure keys simState holds.
- Figure artwork opened: tangents, release path, equal steps, Δv̄ triangle, 1 : 2 arcs and arrows, four option paths right.
- Exactly one correct option in each choice; feedback right; no angular quantities, no a_n formula.
