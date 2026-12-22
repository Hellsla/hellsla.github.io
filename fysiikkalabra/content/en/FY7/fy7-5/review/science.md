VERDICT: PASS
CONTENT-HASH: fcecf26982cf7a2b

## Blocking

## Polish
- assets/sims/fy7/fy7-5/sim.js:896-900 — the new field tint is not uniform: it is deeper in a central band and towards the left and right edges, while the model is a uniform field with a sharp edge. The even crosses carry the meaning, but the deeper edges could be read as a stronger field there. — Keep the tint uniform, or faint enough to read as lighting.
- exit-ticket.json item 2 (answer) — at the instant $t_1$ it calls the rate of change "$\Delta\Phi : \Delta t$". The lesson gives the instantaneous value as the tangent slope, $e(t) = -N\,\mathrm{d}\Phi/\mathrm{d}t$. — Write "the slope of the tangent, $\mathrm{d}\Phi/\mathrm{d}t$".

## Checked
- The sim.js diff is drawing only. overlap, phiAt, eAt, finish, simState, the controls and the adapter are unchanged.
- e_tulo is sampled at x = 0.05 m and e_sisalla at x = 0.15 m, both in the right phases. My recomputation of the English capture's state t = 2.75 s gives Φ = 1.50 mWb, as shown.
- Before/after captures: the curves, steps, axis scales and overlap shading match the model. The shadow and glow do not mislead.
- I recomputed all 31 lesson-answers.py values in one script with my own formulas: they match. The English text has the same numbers with decimal points (0.20 V, 0.80 mV, 8.0 V, 0.30 V, 1.6e-13 N, 0.72 V, 4.8 V, 0.50 V, 20 mWb).
- The graph figure is to scale (breakpoints at 0.5/1.5/2.5/3.5 s, 2.0 mWb, ±20 mV).
- Rod figure: qv×B for an electron points down, so the bottom end is negative, E points down and F_s points up, as captioned.
- koe-1 isolates v and koe-2 isolates N. The initial values are on the control steps. The model answer's e·Δt = −N·ΔΦ = −20 mWb is right.
- kertaus, both predictions, virhe and check-1 each have exactly one correct option, and every distractor's feedback is right.
- Conditions are stated where used (Φ = BA, e = vBl, average versus instantaneous voltage). Scope is within FY7.
- The translation is faithful to the Finnish physics: no claim is added or lost.
