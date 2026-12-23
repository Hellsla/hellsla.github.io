VERDICT: PASS
CONTENT-HASH: d2ed53659363b413

## Blocking
None.

## Polish
- solutions.md, fy5-s3 c: a timing uncertainty of 0.02 s in T is 0.02–0.03 s² in T², close to the intercept 0.028 s². The conclusion rests rightly on the observed scatter (at most 0.005 s²); one clause could say that the scatter turned out smaller than the estimate.

## Checked
- Full review; the packet was full and gave no SCOPE line.
- All 11 answers recomputed from the task data with my own script; they agree with tasks.json within their tolerances.
- s1: 21 m, 2579 kg (rounded down to 2.5 t), 1.9 t more counterweight and then 3.0 t at the tip, 0.60°. With the load's own radius (21.16 m) the angle is still 0.60°.
- s2: γM from each moon separately is 1.266–1.272 · 10¹⁷ m³/s²; mass 1.90 · 10²⁷ kg, synchronous orbit 160 000 km.
- s3: slope 1.982 s²/kg, k = 19.9 N/m, added mass 14 g, largest residual 0.0047 s², 0.433 m/s. The data are marked as simulated.
- s4: 250 Hz, 0.686 m, 5.2 Hz, 94 dB, 1.0 h (the same directly from equal energy).
- The earlier Polish items on s1 b (tolerance), s3 b (calculator fit), s4 (temperature of the signal) and s4 d (tick of the intensity method) are fixed.
- Rubric points add up to 18, 15, 14 and 17; the criteria match the tasks, and other correct methods are accepted.
- s1 d force diagram: only weight and tension; the resultant points towards the axis, the acceleration is drawn apart, and the exaggerated angle is stated.
- All five figures seen in the 390 px captures: axes, points, read points and the signal's 4 ms period are right.
- Scope is FY5. practice.py check OK; the hash was the same at the start and the end.
