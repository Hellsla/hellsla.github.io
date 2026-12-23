VERDICT: PASS
CONTENT-HASH: 09da182113cf9568

## Blocking
None.

## Polish
- solutions.md fy6-s2, "Hyväksytään myös", last line: the lamp voltage of part d is not optional: the task asks for it and a criterion scores it. The Finnish set no longer has this line. Delete it (fix this first).
- figures.json, s2 circuit: the alt text says "cable resistance Rc", but the drawn figure, tasks.json and solutions.md say $R_\text{k}$, and in part d $R_\text{C}$ is lamp C. Write "Rk" in the alt text.
- solutions.md fy6-s1 c, Principle: "heat is produced both in the resistor and inside the battery". Heat is energy in transfer. Write "is transferred as heat", as in the Finnish.
- solutions.md fy6-s2 d: the task asks whether the protection works; add a direct verdict: rated correctly for the cable, but not reliable at so small an overcurrent.
- solutions.md fy6-s2 d, Reasonableness: "Without a fuse … 15 W": the same power flows with the fuse until it blows. Drop the condition.
- solutions.md fy6-s2 d, Find: the voltage of the lamps is missing, although the task asks for it.
- tasks.json fy6-s3 `source_note`: say that the 5.0 m/s of part c is also made up for the task.

## Checked
- Read in full. Numbers match the Finnish by script, except the extra line.
- Recomputed every answer in my own script: all 14 values agree with tasks.json (inside their tolerances), solutions.md and answers.py.
- s1: fit −1.194 V/A and 4.598 V, largest deviation 0.02 V; 2.0 W; 13 %; ±0.08 Ω; creep at most 0.06 Ω; drift speed 0.073 mm/s.
- s2: 2.5 A; 16.7 W; without B 1.76 A, 10.6 V, 18.7 W, cable 2.5 W; with C 4.29 A, 8.6 V, cable 15 W.
- s3: 1.8·10⁻⁷ N; weight 2 %; 13.4 m/s; 14 %; 3.2·10⁻⁹ N. Estimated drag at 5 m/s is about 2.0·10⁻⁷ N, so 5.0 m/s is realistic.
- s4: 14.85 J; 7.99 J; 6.86 J; 46.2 %; 26.4 A; 6.9 kW; 0.30 A; 1.5 m lift.
- Criterion points add up in every part (60 in all); criteria ask only what the task asks.
- Physics terms keep the Finnish meaning. Scope stays inside FY6.
- All four figures viewed rendered in English: polarity, current and field directions, meters, points, line and slope triangle are right.
- Hash the same at the start and at the end.
