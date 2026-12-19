VERDICT: PASS
CONTENT-HASH: 7ea0ab4d82ba1569

## Blocking

## Polish
- lesson.md:232 — "In a ring accelerator ... the magnetic field is strengthened" describes the synchrotron, and the Berkeley caption on line 234 says the cyclotron's field stays the same: it reads as a contradiction. Write "in a ring accelerator such as the LHC", or contrast it with the cyclotron.
- The sim's English controls (shots/fy7-2-sim-1280.png) — the particle-speed slider and the animation-pace selector are both labelled "Speed" (the Finnish has Vauhti and Nopeus), so a student may think "fast" changes v. Rename the pace control, for example "Animation".

## Checked
- The sim.js diff (work queue 91) changes the drawing only. The physics, simState, the adapter and the strings are unchanged. The hit glow sits at the computed d, and the wake follows the stored path.
- I ran the sim's compute() in node. For the proton at 0.20 T: d = 10.44 cm at 1.0 Mm/s and 20.89 cm at 2.0 Mm/s, and vLoppu = v. In Experiment 2 all four particles give y = 0. The predictions, experiments and conclusion quote 10.4 / 20.9 cm, 24 / 48 fN and 0 cm, which is right.
- I recomputed in one script: Key idea 3.20e-14 N, 5.22 cm, 1.64e-26 N; worked example 3.00e5 m/s, 3.324e-26 kg = 20.01 u, Ne-22 at 27.4 cm; revise 8.75e5 m/s and the distractors 1.76e6 / 7.04e6; error 4.57 → 6.46 cm; transfer 0.2252 T with the mistakes 0.159 / 0.00712; check 3 6.22 cm; LHC 1.09e-6 J; ratio 1837; exit 3.0e5 m/s. The English text agrees with all of them.
- The English captures (sim-1280, exp-koe-2-390-1, stamped with this hash) show the redrawn sim with the right force directions and the readout F_m = 3.20·10⁻¹⁴ N.
- The r-graph is to scale. The directions in force-dir, circle-path, the spectrometer and track-sign are right.
- Conditions are stated: v ≪ c, perpendicular entry, uniform fields, gravity neglected, model values.
- Each prediction and check has exactly one correct option, and the distractor feedback is right. The experiments isolate their varied parameter.
- Scope stays inside LOPS FY7. The packet says check_lesson.py was not run for en, but the fi run's i18n check (en 0 errors) passed.
