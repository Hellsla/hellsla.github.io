VERDICT: PASS
CONTENT-HASH: 34eba20b720d72a0

## Blocking
None.

## Polish
- solutions.md, fy5-s3 c: 0.02 s in T is 0.02–0.03 s² in T², about the size of the intercept 0.028 s²; one clause could say the observed scatter (at most 0.005 s²) turned out smaller than the estimate.
- tasks.json, fy5-s1 e, second criterion: "normal acceleration", but "centripetal acceleration" everywhere else; use one term.

## Checked
- Full review; the packet gave no SCOPE line.
- All 11 answers recomputed from the task data with my own script (root finding for the crane, γM from each moon, own line fit, energy dose directly from intensities); every one agrees with tasks.json and solutions.md within tolerance.
- s1: 21 m; 2579 kg, rounded down to 2.5 t; at most 1.92 t added, then 3058 kg, so 3.0 t; 608 kNm with two tonnes; 0.598° (0.602° with the load's own radius, still 0.60°).
- s2: γM per moon 1.266–1.272 · 10¹⁷ m³/s²; 1.90 · 10²⁷ kg; 160 100 km, the same from Io by Kepler's ratio.
- s3: slope 1.982 s²/kg, intercept 0.0278 s², k = 19.9 N/m, added mass 14 g, largest residual 0.0047 s²; through the origin 18.9 N/m; 0.433 m/s. The data are marked as simulated.
- s4: 250 Hz, 0.686 m, 5.2 Hz, 94 dB, 1.0 h, dose 3.0 times the reference, 0.13 W.
- Rubric points add up in every part (18, 15, 14, 17); criteria match the tasks; other correct methods are accepted.
- Every sentence read against the Finnish text: same physics, conditions and numbers (compared line by line by script; only figure positions, decimal marks and number words differ).
- Force diagram text and the figure labels in figures.json agree with the solution's symbols (m_j, m_c). The drawings were seen in the Finnish captures; the English ones were not captured.
- Scope is FY5. practice.py check OK; the hash was the same at the start and the end.
