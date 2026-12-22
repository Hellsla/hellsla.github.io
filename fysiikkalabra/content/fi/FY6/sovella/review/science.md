VERDICT: PASS
CONTENT-HASH: df92efd4c0819d1f

## Blocking
None.

## Polish
- solutions.md fy6-s2 d: the task asks whether the protection works, but the answer gives no direct verdict. Add: the fuse is rated correctly for the cable, but does not reliably cut off so small an overcurrent.
- solutions.md fy6-s2 d, Järkevyys: "Jos sulaketta ei olisi … 15 W": the same power goes to the cable also with the fuse until it blows. Drop the condition.
- solutions.md fy6-s2 d, Kysytty: the voltage of the lamps is missing from the list, although the task asks for it.
- tasks.json fy6-s3 `source_note`: say that the 5,0 m/s of part c is also made up for the task ("Mittauksessa … saadaan").
- solutions.md fy6-s1, Yleisiä virheitä: "$R_\text{s}$ laskee $U : I$" should be "$R_\text{s}$ lasketaan jakolaskulla $U : I$".

## Checked
- Changes since the last pass: the energy symbol is W everywhere in s4 (task answer name, rubric, solution, accepted methods, W₁, W₂, ΔW); no E is left there. The \tfrac changes leave every formula and number as it was.
- Moved graph label ΔI = 0,50 A: now above the slope triangle's horizontal side, covering no point or line.
- Recomputed every answer in my own script: all agree with tasks.json, solutions.md and answers.py.
- s1: fit −1,194 V/A and 4,598 V, largest deviation 0,02 V; 2,0 W; 13 %; ±0,08 Ω; creep at most 0,06 Ω; drift speed 0,073 mm/s.
- s2: 2,5 A; 16,7 W; without B 1,76 A, 10,6 V, 18,7 W, cable 2,5 W; with C 4,29 A, 8,6 V, cable 15 W.
- s3: 1,8·10⁻⁷ N; weight 2 %; 13,4 m/s; 14 %; 3,2·10⁻⁹ N. Estimated drag at 5 m/s is about 2,0·10⁻⁷ N, close to the electric force, so 5,0 m/s is realistic.
- s4: 14,85 J; 7,99 J; 6,86 J; 46,2 %; 26,4 A; 6,9 kW; 0,30 A; 1,5 m lift.
- Criterion points add up in every part (15 + 15 + 16 + 14 = 60); each criterion asks only what the task gives and asks.
- Scope stays inside FY6; heat wording, capacitor safety, model assumptions and rounding reasons are right.
- All four figures viewed rendered at 390 px: polarity, current and field directions, meters, graph points and slope triangle are right.
- Hash the same at the start and at the end.
