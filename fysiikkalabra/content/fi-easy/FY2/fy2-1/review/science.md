VERDICT: PASS
CONTENT-HASH: 39a5eaecbe2e04d5

## Blocking

## Polish
- inquiry.json `data` text — "Pallo ja lattia muodostavat eristetyn systeemin" leaves out the air the ball moves through, while `check-3` uses pallo, lattia and ilma — write "Pallo, lattia ja ilma" here too.
- inquiry.json `virhe` correct-option feedback — "Lämpöenergia on yhtä suuri kuin auton alkuperäinen liike-energia" — write "Lämpöenergian kasvu on yhtä suuri …".
- lesson.md hydropower figcaption — "potentiaalienergia muuttuu turbiinissa liike-energiaksi" — the water's potential energy becomes the water's kinetic energy, which turns the turbine. Optional (C-level).

## Checked
- Definitions: the energy forms (they match the teacher's worksheet), heat as energy in transfer with net flow from warmer to colder, thermal energy kept apart from temperature; "isolated system" stated wherever E_alussa = E_lopussa is used.
- Scope: no E_k/E_p expressions, W = Fs or Q = cmΔT; "lämpöenergia" used as the guardrails allow for FY2.
- Worked example: 840 J − 720 J = 120 J, solved in symbols first, rounding justified, the reasonableness check real (14 %).
- Recomputed in one script: data task 0,29 J, siirto 335 kJ, check-2 2380 J → 2,4·10³ J (two significant figures justified), exit ticket 3,8 kJ.
- Simulation: equation of motion for a point on a parabola with a constant friction force μmg along the track is correct; E_lämpö is the friction work, accumulated separately. My own midpoint integrator reproduces every value quoted (exp-1 63/918, 862/119, 424/557 J; exp-2 mechanical 981 → 469 → 143 J, thermal 0 → 512 → 838 J; sum 981 J).
- The model box states the constant friction per metre and that air resistance is ignored; values are called model values.
- Experiments: kitka and h0 locked, t varied; the adapter and simState provide every measured key; slider steps reach the suggested times.
- Figure `sailyminen` is to scale (0,16 px/J; the middle skater is at h/h0 ≈ 0,38 against 0,375). Option figures in pred-1 match their options.
- Exactly one correct option in every choice item, distractor feedback is right, and the explain model answers agree with the theory.
