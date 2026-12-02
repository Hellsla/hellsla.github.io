VERDICT: PASS
CONTENT-HASH: 85343cad525f8a4a
(Audit, not a gate report. The hash comes from `units.py hash fy9-voimat --lang fi-easy` and was the same at the start and the end; `practice.py hash fy9-voimat` returns only the empty-input hash. Line numbers refer to `content/fi-easy/units/fy9-voimat/sovella/review/packet-science.md`.)

## Critical
None.

## Major
- **The same drag constant k for a heavier skydiver: s7 d (task l. 1858, concept criterion l. 1866, solution l. 2605) and the aineisto activity (l. 429). Type B.** The text says the jumpers have "the same position and the same kind of gear, so k is the same", and the solution adds that air resistance "depends on speed and position, not on mass". k also depends on body size. A 100 kg jumper is usually larger than a 75 kg one, so k is the same only by assumption, and a rubric point rewards the incomplete reason. This also contradicts s6 c (l. 2490), which says the heavier father has a larger air resistance because he is bigger. Fix: state the assumption in the task ("oletetaan, että $k$ on sama") and in the criterion.

## Minor
- **kaksi-kappaletta, 49,1 N feedback (l. 566). Type A, small.** The feedback says the sum of the weights would be the pulley mount's force "at rest". Unequal masses cannot stay at rest unless someone holds them. While they move, the mount's force is $2T \approx 47\,\text{N}$, not 49 N. Keep only "Lanka vetää kumpaakin kappaletta voimalla $T$…".
- **tarkistus-2 (l. 738). Type B.** The question gives a sliding-friction coefficient but never says that the boxes move. Add "Laatikot liukuvat".
- **Criteria that ask for something the question does not.** tarkistus-3 criterion 4 (l. 774) requires the assumption that friction does not depend on contact area. The s1 c "assumptions" criterion (l. 965) requires a statement about the model. Neither question asks for assumptions.
- **Recognition chart, "pysyy paikallaan" box (l. 161).** In $F \le F_{\mu_0}$ the symbol $F$ is undefined. It can be read as the pull or as the friction; write $F_\mu \le F_{\mu_0}$.
- **key_concepts "rajanopeus" (l. 80). Borderline C.** "Suurin nopeus, jonka putoava kappale saavuttaa" holds only for a fall from rest. "Nopeus, jota kohti…" would be exact.
- **vinoveto Järkevyys (l. 639).** It gives the effect of the slanted pull as "noin 15 %". From 0,308 to 0,360 is 17 %.
- **answers.py l. 2798.** `a_start`/`T_start` (1386,8 N) is a leftover that no task uses.

## Checked
I recomputed every number with my own formulas in one script (scratchpad `rc.py`). It covers all eight tasks and every part, the least-squares fit of s3 (k = 1,175 1/kg, F₀ = 0,239 N, intercept −0,281), the lt items, aineisto (981 N; the vt figure model gives v_T 47,6/61,4 m/s), nosturi, vinoveto, pulkkamäki, lentopallo, tarkistus-2 and all their mistake values, kaksi-kappaletta (T = 23,5 N), virhe-rinne, the exit ticket (85,0 N) and teacher.md's extra question (0,12 kg). All of them agree with my values. The s7 points fit $v = 48\tanh(gt/48)$. The s8 plate figure ends its braking phase at 8,67 s (the task says 8,7 s, consistent). Points: every criterion sum matches its part, and the total is 131 as teacher.md says. Every choice item has exactly one correct option, and the distractor feedback is right. The hihna figure has exactly one error (the friction direction). The kalteva figure is to scale ($G_y = N$, $G_x = G\sin\alpha$, measured from the raster). Friction terminology follows the guardrails. §12: compared with fi, the inline math in unit.md and solutions.md is identical, and so are all answers, tolerances, mistakes, points and correct options. The simplifications ("kohdistuu eli osuu", "mukautuu eli muuttuu tilanteen mukaan") change no physics.

## Scores (1–5)
Definitions 5 · Models and conditions 4 · Causality 5 · Quantitative 5 · Internal consistency 4 · Assessment 4 · §12 physics fidelity 5
