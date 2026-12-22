VERDICT: PASS
CONTENT-HASH: 07b337aa5130495a

## Blocking

## Polish
- lesson.md:232 — "Rengaskiihdyttimessä ... magneettikenttää vahvistetaan" describes the synchrotron, and the Berkeley caption on line 234 says the cyclotron's field stays the same: it reads as a contradiction. Write "LHC:n kaltaisessa rengaskiihdyttimessä", or contrast it with the cyclotron in one clause.

## Checked
- The sim.js diff (work queue 91) changes the drawing only. compute(), the Boris step, the forces, simState, the adapter and the controls are unchanged. The hit glow sits at the computed d, and the wake follows the stored path.
- I ran the sim's compute() in node. For the proton at 0,20 T: d = 5,22 / 10,44 / 15,66 / 20,89 cm at v = 0,5…2,0 Mm/s, and vLoppu = v. In koe-2 (150 kV/m, 0,15 T) all four particles give y = 0. These match the predictions, the experiments and the johtopäätös.
- The captures after the change are correct. B out of the page: the proton curves down and hits at about 10,4 cm. B into the page: it curves up. In the selector F_s points up and F_m down, equal. H⁻ curves the opposite way. The grid is to scale.
- I recomputed in one script: Ydinajatus 3,20e-14 N, 5,22 cm, mg 1,64e-26 N; esimerkki 3,00e5 m/s, 3,324e-26 kg = 20,01 u, Ne-22 at 27,4 cm; kertaus 8,75e5 m/s and the distractors 1,76e6 / 7,04e6; virhe 4,57 → 6,46 cm; siirto 0,2252 T with the mistakes 0,159 / 0,00712; tarkistus-3 6,22 cm; LHC 1,09e-6 J; ratio 1837; exit 3,0e5 m/s.
- The r-graph is to scale (10,625 px/cm), with points at 5,22, 10,44 and 20,89 cm.
- Directions are right in force-dir, circle-path (clockwise), the spectrometer (B₂ bends the ions down, the heavier one lands farther out) and track-sign (negative).
- Conditions are stated: v ≪ c, perpendicular entry, uniform field, gravity neglected with its size given, model values.
- Each prediction and check has exactly one correct option, and the distractor feedback is right. The experiments lock everything except the varied parameter, and simState gives d, vLoppu, poikkeama, Fm15 and Fs15.
- Scope matches LOPS FY7 and the täsmennys. W = qU is only revised.
