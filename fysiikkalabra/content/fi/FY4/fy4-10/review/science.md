VERDICT: PASS
CONTENT-HASH: c3e28031198f3bb4

## Blocking

## Polish
- content/fi/FY4/fy4-10/inquiry.json:151 — `calc` says E_sis is computed from the damper's work only; model.js also adds the energy left in the bumper when the velcro sticks or a soft bumper relaxes on its own (the `model` box says the velcro part) — add "ja kokoon jääneen puskurin energiasta".
- lessons/FY4/fy4-10/sim-spec.md:1 — still describes kinetic-energy bars per glider; the sim now draws one stacked column E_k + E_p + E_sis — update the spec.

## Checked
- Recomputed with closed formulas, equal to lesson-answers.py: worked example 1.14 m/s, 38.25 to 32.49 kJ, 15 %; kertaus 0.30; virhe 0.025 and 0.475; siirto 1.0, mistakes 0.706 and 5.76; check-2 0.15, mistakes 0.60 and 0.20.
- The 0.706 feedback is right: 2.4 m/s relative to the boat gives 120/170 m/s.
- Experiments 1-3 at m2 = 0.20, 0.40, 0.60 kg: exact solutions, model.js and simState in the browser agree with every number in the feedback; only m2 varies.
- model.js over 4 situations, all masses and a grid of v1, v2: total momentum constant to 1e-15 kg m/s, E_k + E_p + E_sis to 3e-6 J. Conservation is a result, not an input.
- Browser during contact: forces equal and opposite, on the right gliders; E_k dips while E_p or E_sis grows, the column stays at the dashed total; the model box says so.
- The law's condition (external sum zero or negligible impulse) is the same in theory, formula, summary, tasks and exit ticket.
- Third-law derivation, equal-mass elastic argument, explosion and clay ball with the Earth: mechanism correct.
- Every choice has exactly one right option; distractors wrong for the reason given.
- Figures viewed: hero, vuorovaikutus, tarra (v halved, p equal), tyypit, Ennuste 2 options; Ennuste 3 options from their code. Directions and lengths right.
- Scope: one-dimensional only. Hash the same at start and end.
