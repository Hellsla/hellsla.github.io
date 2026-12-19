VERDICT: PASS
CONTENT-HASH: 81d30fbc3134fc15

## Blocking

## Polish
- assets/sims/fy7/fy7-5/sim.js:896-900 — the new field tint is not uniform: it is deeper in a central band and towards the left and right edges, while the model is a uniform field with a sharp edge. The even crosses carry the meaning, but the deeper edges could be read as a stronger field there. — Keep the tint uniform, or faint enough to read as lighting.
- exit-ticket.json item 2 (answer) — at the instant $t_1$ it calls the rate of change "$\Delta\Phi : \Delta t$". The lesson gives the instantaneous value as the tangent slope, $e(t) = -N\,\mathrm{d}\Phi/\mathrm{d}t$. — Write "tangentin kulmakerroin $\mathrm{d}\Phi/\mathrm{d}t$".

## Checked
- The sim.js diff is drawing only (gradient, cross halo, coil shadow and wire shading, curve glow, dot halo, arrow edge). overlap, phiAt, eAt, finish, simState, the controls and the adapter are unchanged.
- e_tulo is sampled at x = 0.05 m and e_sisalla at x = 0.15 m, both in the right phases. My recomputation of the captured state t = 3.29 s gives Φ = 0.42 mWb, as shown.
- Before/after captures at 390 and 1280 px: the curves, steps, axis scales and green overlap shading match the model. The shadow and glow do not read as a second coil or a second curve.
- I recomputed all 31 lesson-answers.py values in one script with my own formulas: they match, and the lesson and inquiry numbers match them.
- The graph figure is to scale (32 px/mWb, 89.75 px/s, breakpoints at 0.5/1.5/2.5/3.5 s, ±20 mV).
- Rod figure: qv×B for an electron points down, so the bottom end is negative, E points down and F_s points up.
- koe-1 isolates v and koe-2 isolates N. The optional speeds give −30.0 mV/0.67 s and −10.0 mV/2.00 s (8 s fits the axis). The model answer's e·Δt = −20 mWb is right.
- kertaus, both predictions, virhe and check-1 each have exactly one correct option, and every distractor's feedback is right.
- Conditions are stated where used: Φ = BA (uniform field perpendicular to the loop), e = vBl (v, l and B mutually perpendicular), average versus instantaneous voltage. Scope is within FY7.
