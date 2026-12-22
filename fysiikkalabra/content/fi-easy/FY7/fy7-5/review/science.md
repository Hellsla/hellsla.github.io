VERDICT: PASS
CONTENT-HASH: 91d684009e24aaae

## Blocking

## Polish
- assets/sims/fy7/fy7-5/sim.js:896-900 — the new field tint is not uniform: it is deeper in a central band and towards the left and right edges, while the model is a uniform field with a sharp edge. The even crosses carry the meaning, but the deeper edges could be read as a stronger field there. — Keep the tint uniform, or faint enough to read as lighting.
- exit-ticket.json item 2 (answer) — at the instant $t_1$ it calls the rate of change "$\Delta\Phi : \Delta t$". The lesson gives the instantaneous value as the tangent slope, $e(t) = -N\,\mathrm{d}\Phi/\mathrm{d}t$. — Write "tangentin kulmakerroin $\mathrm{d}\Phi/\mathrm{d}t$".

## Checked
- The sim.js diff is drawing only. overlap, phiAt, eAt, finish, simState, the controls and the adapter are unchanged.
- e_tulo is sampled at x = 0.05 m and e_sisalla at x = 0.15 m, both in the right phases. The fi-easy sim capture (initial state, 390 px) shows the right axes and readout.
- Before/after captures: the curves, steps, axis scales and overlap shading match the model. The shadow and glow do not mislead.
- I recomputed all 31 lesson-answers.py values in one script with my own formulas: they match, and the selkokieli text carries the same numbers.
- The graph figure is to scale (breakpoints at 0.5/1.5/2.5/3.5 s, 2.0 mWb, ±20 mV).
- Rod figure: qv×B for an electron points down, so the bottom end is negative, E points down and F_s points up.
- koe-1 isolates v and koe-2 isolates N. The model answer's e·Δt = −N·ΔΦ = −20 mWb is right.
- kertaus, both predictions, virhe and check-1 each have exactly one correct option, and every distractor's feedback is right.
- Splitting the sentences kept every condition. The added definition of a homogeneous field ("joka paikassa yhtä voimakas ja samansuuntainen") is correct.
- Scope is within FY7 (no self-induction).
