VERDICT: PASS
CONTENT-HASH: 7bddc94e2f58dc55

Delta review of the added tasks s10-s16 only (tasks.json, solutions.md, answers.py). The rest of the unit (unit.md, inquiry, tasks s1-s9) is unchanged: the diff against origin/main shows only the tasks.json intro (nine to sixteen tasks), the added s10-s16 blocks and the review notes. No SCOPE line: the earlier passed version is not in git history. This fi-easy version carries the same physics as fi: every number in the task texts, answers and solutions of s10-s16 matches fi (token-by-token comparison), point splits and tolerances are identical, and the direction statements (clockwise from above; current away from the viewer) match.

## Blocking
None.

## Polish
1. s16 b Järkevyys: "noin 3 % vapaan pudotuksen loppunopeudesta, mikä vastaa aikojen suhdetta 0,45/6,8" is loose. 0,147/4,43 = 3,3 %, but 0,45/6,8 = 6,6 %: the free-fall final speed is twice the mean speed. The numbers are right, only the "vastaa" link is wrong.
2. s14 d: t = 2,0 ms has two significant figures, so 191 V (three) is justified only by 230 V. The tolerance accepts 1,9*10^2 V.
3. s12 a/s13 a: a rubric criterion asks for a remark the task does not ask for (v is independent of mass and charge; the origin-line reason). Not blocking.

## Checked
One script recomputed every s10-s16 value from the task data:
- s10: e = 0,16 V, I = 0,32 A, F = 32 mN, P = Fv = e^2/R = 51 mW. Clockwise from above is right (flux up and growing, induced field down); the force opposes the motion.
- s11: v = 0,99 and 2,8 m/s; the six speeds; sum vU = 9,49 and sum v^2 = 23,54, so k = 0,403 V s/m; 8,06 microWb (8,1); ratios 0,42 to 0,39 fall systematically; 1,79 V at 1 m (an extrapolation, flagged as unreliable).
- s12: E = 45 kV/m, v = 150 km/s (0,05 % of c), r20 = 62,2 mm, diameter difference 12,4 mm. The selector argument holds.
- s13: k = 0,914 g/A (sums 20,79 and 22,75), B = 0,179 T and 0,195 T (+9 %). Direction: B to the right, the force on the wire is downward (the reading falls, Newton III), so the current is away from the viewer; I checked with F = I l x B.
- s14: 125 Hz, 17,0 V, 12,0 V, 12,0 W, 24,1 W, 325 V, 191 V (36 degrees).
- s15: N2 = 100, P = 10 W, P_in = 11,96 W, eta = 83,6 %, 325 V, 73,5 mA, and P = (1/2)u0 i0 = 11,96 W. The ideal-turns-ratio assumption is stated.
- s16: free fall 0,452 s (the plastic tube's 0,45 s agrees), v = 0,147 m/s, P = 17,3 mW, 6,8/0,45 = 15. The Lenz argument is right (the flux grows below the magnet and falls above it), as are the slit tube and the reversed magnet.
- Tolerances accept the rounded model answers. Criteria sum to each part's points. Hyväksytään myös is present. The scope is FY7 and earlier tools. No data presented as measured is invented: the sources are marked "example".
- `python3 scripts/practice.py check units/fy9-magnetismi-valo` returns OK for fi, en and fi-easy (16 tasks, 247 points). The hash was the same at the start and the end.
