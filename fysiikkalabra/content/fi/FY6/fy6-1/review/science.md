VERDICT: PASS
CONTENT-HASH: ccfc37334b721ee5

## Blocking
None.

## Polish
- kalvot.json, row fy6-1/9 — "Kuinka moninkertaisen energian se siirtää?" follows a line about both batteries, so "se" is unclear — write "Kuinka moninkertaisen energian $3{,}0\,\text{V}$:n paristo siirtää?".

## Checked
- Full review of lesson.md, inquiry.json, exit-ticket.json, lesson-answers.py, sim-spec.md and sim.js; the changed slide row and all changed rows read in context.
- Recomputed with my own script: 180 C and 1,1 · 10²¹ electrons, 0,200 A, 432 kJ and 0,12 kWh, 5400 C and 1,5 Ah, 6,0 J, 3 · 10¹⁷ electrons per dot; all agree, and so do the mistake values.
- Symbol figure rendered from lesson.md: A beside virtamittari, V beside jännitemittari, long thin line plus; the alt text and the paragraph say the same.
- Definitions of current, voltage, conductor and insulator; mean current stated; wire and battery resistance neglected where 1,5 J per coulomb is used.
- Current direction and electron direction opposite in text, figures' alt texts and sim code; delay finite, not zero.
- Every choice item has one right option; feedback names the right physics.
- Simulation, by reading the code (not run): I = U : (n · 15 Ω), 1,00 / 2,00 / 3,00 C with one lamp and 1,00 C with two cells and two lamps; exp-1 varies only the cells, exp-2 only the lamps; its limits are stated.
- The new electron-speed sentence (faster in the picture than in a real wire) is right.
