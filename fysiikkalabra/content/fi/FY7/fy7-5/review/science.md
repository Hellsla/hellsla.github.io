VERDICT: PASS
CONTENT-HASH: b690405b3b7325f6

## Blocking

## Polish
- assets/sims/fy7/fy7-5/sim.js:39 — in "liikuta itse" the step in which the coil crosses a field edge takes e from the side it ends on, so that single point can differ from the slope of Φ. — Record e = −N(Φ_new − Φ_old) : dt, or leave it.
- inquiry.json, simulaatio `model` — "jännite lasketaan vauhdistasi": e comes from the coil's own speed, which follows the pointer with a short delay. — "jännite lasketaan käämin todellisesta vauhdista".
- inquiry.json, ennuste-vauhti, third option's feedback — "jännite kasvaa arvosta −20,0 mV arvoon −40,0 mV": the signed value falls. — "jännitteen suuruus kasvaa".
- inquiry.json, johtopaatos, criterion 3 — at 0,15 m/s the recorded values give −30,0 · 0,67 = −20,1 mV·s. — "likimain sama".
- lesson.md, figure rod — the crosses are left out beside the rod, although the aria-label says they are evenly spaced and the field is homogeneous. — Even grid, or drop "tasavälein".

## Checked
- All 31 values of lesson-answers.py recomputed with own formulas (the simulation's from a numerical derivative of Φ): all agree. Both Pysähdy answers, 8,0 V and 0,30 V, are right.
- Conditions stated where used: Φ = BA (homogeneous, perpendicular), e_ka as a mean against the instantaneous e, e = vBl (mutually perpendicular).
- Rod figure: B into the page and v to the right give F_m on the electron downwards, F_s upwards, equal lengths; + end, − end and E agree.
- Flux figure: 5, 3 and 0 lines through the loop. Graph figure: values, times and signs agree with e = −NΔΦ/Δt.
- Simulation run in the browser at v = 0,05–0,20 m/s and N = 1, 5, 10, 20: e_tulo, t_tulo and e_sisalla equal −NBlv, l/v and 0.
- "Liikuta itse" run with test moves: e = 0 at rest at partial flux and wholly inside; +20 mV backing out of the left edge and +20 mV leaving on the right at 0,10 m/s.
- koe-1 and koe-2 isolate v and N; by the code, a locked control forces the constant-speed run.
- Each choice task has exactly one correct option; distractors, mistake values and feedback numbers are right.
- Model answers, summary, misconception and exit ticket agree with the theory.
- Scope: no self-induction; Lenz's direction is left to the next chapter.
