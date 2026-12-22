VERDICT: PASS
CONTENT-HASH: 138b74e6cd6705e0

## Blocking
None.

## Polish
- figures.json — the s2 circuit labels the cable resistance $R_\text{c}$, but tasks.json and solutions.md use $R_\text{k}$, and in part d $R_\text{C}$ is lamp C. Use $R_\text{k}$ in the figure and its alt text (fix this first).
- solutions.md fy6-s2 d — the task asks whether the protection works, but the answer gives no direct verdict. Add: the fuse is rated correctly for the cable, but does not reliably cut off so small an overcurrent.
- solutions.md fy6-s2 d, Reasonableness — "Without a fuse … 15 W": the same power goes to the cable also with the fuse until it blows. Drop the condition.
- fy6-s2 d, Find — the voltage of the lamps is missing from the list, although the task asks for it.
- fy6-s3 `source_note` — say that the 5,0 m/s of part c is also made up for the task.
- solutions.md fy6-s2, "Hyväksytään myös" — the lamp voltage of part d is not optional: the task asks for it. Delete the line.

## Checked
- The Blocking item of the earlier Finnish report (s4 d) is fixed: the task now says that the capacitor is charged to 300 V and no flash has been fired, so 0,30 A is the only answer.
- Recomputed every answer in my own script; all agree with tasks.json, solutions.md and answers.py.
- s1: fit −1,194 V/A and 4,598 V, largest deviation 0,02 V; 2,0 W; 13 %; ±0,08 Ω; creep at most 0,06 Ω; drift speed 0,073 mm/s.
- s2: 2,5 A; 16,7 W; without B 1,76 A, 10,6 V, 18,7 W, cable 2,5 W; with C 4,29 A, 8,6 V, 15 W in the cable.
- s3: 1,8·10⁻⁷ N; weight 2 %; 13,4 m/s; 14 %; 3,2·10⁻⁹ N. Estimated drag at 5 m/s is about 1,8·10⁻⁷ N, so 5,0 m/s is realistic.
- s4: 14,85 J; 6,86 J; 46,2 %; 26,4 A; 6,9 kW; 0,30 A.
- Points add up in all 16 parts; each criterion asks only what the task gives and asks.
- Scope stays inside FY6; heat wording, capacitor safety and rounding reasons are right.
- Figures judged from figures.py and figures.json, not viewed rendered: polarity, current and field directions, graph points and slope triangle are right.
- Hash the same at the start and at the end.
