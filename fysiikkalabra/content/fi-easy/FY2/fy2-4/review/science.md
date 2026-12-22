VERDICT: PASS
CONTENT-HASH: 06bc7718f55fa0c1

## Blocking

## Polish
- assets/sims/fy2/fy2-4/sim.js:852 (note "Nuolten paksuudet ovat suhteessa tehoihin") — the input arrow is always 100 px whatever $P_\text{o}$ is, so a student who moves the slider and sees no change in thickness may be puzzled; the calc box explains it — consider "suhteessa toisiinsa (osuuksina otetusta tehosta)".
- inquiry.json ennuste-2, option "Noin 30 %" feedback — "Hehkulampun lanka on paljon kuumempi" compares with an LED, which has no filament; better: "Hehkulampussa valoksi muuttuu paljon pienempi osa kuin ledissä, koska suurin osa energiasta lähtee kuuman langan lämpönä ja infrapunasäteilynä."
- inquiry.json koe-1 intro — the stated reason for locking $P_\text{o}$ (a real engine's efficiency depends on load) is about real engines, but the model's η is constant anyway, so the lock is not what isolates the variable. The text is correct. It could just say that the model does not show the load dependence.
- inquiry.json check-patteri, option "Noin 50 %" feedback — "johtojen lämpeneminen on hyötyä" holds only for wiring inside the heated room. Level C, but "patterin lämpeneminen" alone would be cleaner.

## Checked
- One script recomputed every number in lesson-answers.py from the task texts with my own formulas (figures 100 J → 5/95 J, 60 W/10 W lamps → 57/7 W, kettle 36 kJ, retrieval 1800 J, koe-1 600/150/450 kJ and 75 %, koe-2 400/20 and 800/40 J, transfer 250 W with mistakes 1250 and 15 000 W, motor 80 % with mistakes 20 and 125 %, error-spotting 30 % vs 333 %, Sankey cm example 80 %). All agree. The exit ticket (70 %, 150 J; 50 W, 150 W) and the option feedback numbers (24 kW; 24 W/16 W; 2 W/38 W; 15/45 kW) are also right.
- The definitions of hyötysuhde, hyötyenergia and häviöt match the glossary and the guardrail wording: the limit is at most 100 %, real devices often fall below it, and a resistance heater is about 100 %. Useful energy depends on the device's purpose. The fact that the 100 % cap comes from energy conservation is said consistently.
- Scope: a single device's efficiency with a Sankey diagram, P = E/t, with no chain product and no heat-engine cycle or Carnot limit. The FY2 term "lämpöenergia" is used.
- The worked example derives the result symbolically first, rounds to 2 significant figures for a stated reason, and has a real check. The numeric solutions are complete.
- The typical η values are realistic and the lesson says they are rounded and typical. The petrol engine's dependence on load is stated in the theory, the sim box and the summary.
- Sim: split() implements P_a = ηP_o, E = Pt, E_h = E_o − E_a. Arrow thicknesses are η·100 and (1−η)·100 px. simState gives Eo/Ea/Eh. The slider ranges reach 60 000 W and 40 W.
- The koe-1 and koe-2 captures after "Aseta alkutila" show the right device, P_o, t = 10 s and readouts (600/150/450 kJ; 400/20/380 J).
- Figures 10 and 11 are drawn to scale (5 %, 60:10 = 6×, equal 3 W arrows). The option figures show 40 W.
- Every choice item has exactly one correct option, and each distractor's feedback names the actual error.
- The johtopaatos and tarkistus-3 model answers agree with the theory, and they call the sim's numbers model values.
