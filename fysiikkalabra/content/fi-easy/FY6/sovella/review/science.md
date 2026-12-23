VERDICT: PASS
CONTENT-HASH: 77589f86871628a6

## Blocking
None.

## Polish
- solutions.md fy6-s1, Yleisiä virheitä: "$R_\text{s}$ laskee $U : I$" should be "$R_\text{s}$ lasketaan jakolaskulla $U : I$" (fix this first).
- solutions.md fy6-s2 d: the task asks whether the protection works, but the answer gives no direct verdict. Add: the fuse is rated correctly for the cable, but does not reliably cut off so small an overcurrent.
- solutions.md fy6-s2 d, Järkevyys: "Jos sulaketta ei olisi … 15 W": the same power goes to the cable also with the fuse until it blows. Drop the condition.
- solutions.md fy6-s2 d, Kysytty: the voltage of the lamps is missing, although the task asks for it.
- tasks.json fy6-s3 `source_note`: say that the 5,0 m/s of part c is also made up for the task.

## Checked
- Read in full. Every number in tasks.json and solutions.md compared by script with the Finnish set: no differences.
- Recomputed every answer in my own script: all 14 values agree with tasks.json (inside their tolerances), solutions.md and answers.py.
- s1: fit −1.194 V/A and 4.598 V, largest deviation 0.02 V; 2.0 W; 13 %; ±0.08 Ω; creep at most 0.06 Ω (corrected fit 1.13 Ω, inside 1.1…1.2 Ω); drift speed 0.073 mm/s.
- s2: 2.5 A; 16.7 W; without B 1.76 A, 10.6 V, 18.7 W, cable 2.5 W; with C 4.29 A, 8.6 V, cable 15 W.
- s3: 1.8·10⁻⁷ N; weight 2 %; 13.4 m/s; 14 %; 3.2·10⁻⁹ N. Estimated drag at 5 m/s is about 2.0·10⁻⁷ N, close to the electric force, so 5.0 m/s is realistic.
- s4: 14.85 J; 7.99 J; 6.86 J; 46.2 %; 26.4 A; 6.9 kW; 0.30 A; 1.5 m lift.
- Criterion points add up in every part (60 in all); each criterion asks only what the task gives and asks.
- The added explanations are right: source voltage as the voltage at zero current, homogeneous field, dielectric strength, short-circuit current, loop rule, "idealisoitu". Splitting the sentences lost no condition or cause.
- Scope stays inside FY6; heat wording, capacitor safety and rounding reasons are right.
- All four figures viewed rendered: polarity, current and field directions, meters, points, line and slope triangle are right.
- Hash the same at the start and at the end.
