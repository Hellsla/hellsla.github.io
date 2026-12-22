VERDICT: PASS
CONTENT-HASH: 47f57ecb9c39cc40

## Blocking

## Polish
- lesson.md:313 — The summary says "Massaspektrometri erottaa ionit massan mukaan, koska säde on verrannollinen massaan" without the theory section's condition "samalla vauhdilla ja varauksella" (after acceleration by the same voltage, r ∝ √m). Write "samalla vauhdilla liikkuvat ionit" as the standard text does.
- lesson.md (Hiukkaskiihdytin) — "Rengaskiihdyttimessä ... magneettikenttää vahvistetaan" comes right after the cyclotron caption "Kenttä pysyy samana": add "kuten LHC:ssä", or contrast the two.

## Checked
- The sim.js diff (work queue 91) changes the drawing only. The physics, simState, the adapter and the controls are unchanged. The hit glow sits at the computed d, and the wake follows the stored path.
- I ran the sim's compute() in node. For the proton at 0,20 T: d = 10,44 cm at 1,0 Mm/s and 20,89 cm at 2,0 Mm/s, and vLoppu = v. In koe-2 all four particles give y = 0. The predictions, experiments and johtopäätös quote 10,4 / 20,9 cm, 24 / 48 fN and 0 cm, which is right.
- I recomputed in one script: Ydinajatus 3,20e-14 N, 5,22 cm, 1,64e-26 N; esimerkki 3,00e5 m/s, 3,324e-26 kg = 20,01 u, Ne-22 at 27,4 cm; kertaus 8,75e5 m/s and the distractors 1,76e6 / 7,04e6; virhe 4,57 → 6,46 cm; siirto 0,2252 T with the mistakes 0,159 / 0,00712; tarkistus-3 6,22 cm; LHC 1,09e-6 J; ratio 1837; exit 3,0e5 m/s. The text agrees with all of them.
- The added explanations are physically right: kohtisuora, homogeeninen kenttä, keskeisvoima, ioni, isotooppi, nopeusvalitsin.
- The capture exp-koe-1-390-1 (stamped with this hash) shows the redrawn sim with the koe-1 initial state locked, and F_m on the proton points down.
- The r-graph is to scale. The directions in force-dir, circle-path, the spectrometer and track-sign are right.
- Conditions are stated: v ≪ c, perpendicular entry, uniform fields, gravity neglected, model values.
- Each prediction and check has exactly one correct option, and the distractor feedback is right. The experiments isolate their varied parameter.
- Scope matches LOPS FY7. The packet says check_lesson.py was not run for fi-easy, but the fi run's i18n check (fi-easy 0 errors) passed.
