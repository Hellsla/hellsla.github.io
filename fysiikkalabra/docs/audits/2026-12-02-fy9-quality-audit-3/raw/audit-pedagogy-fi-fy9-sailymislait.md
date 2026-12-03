VERDICT: PASS
CONTENT-HASH: e80208732b9a22f9
(audit mode, full, round 1. Hash from `practice.py hash units/fy9-sailymislait`; the bare form `practice.py hash fy9-sailymislait` returns the empty-input hash e3b0c44298fc1c14. The unit hash in the packet is a309dc117dbd635f.)

## Blocking
None.

## Findings

**Major**
1. s7 and s8 are guided calculations (target: tasks.json s7, s8). s7 a–c read two bar values and apply E_p = mgh, W = ΔE and v = sqrt(2E/m). s8 a–c is an impulse, speed, E_k, height chain, and every part names its quantity: "Määritä jalan palloon kohdistama impulssi", "Laske pallon liike-energia ... ja korkeus". Part s8a hint 1 even says "Mikä suure saadaan voiman ja ajan kuvaajan ... alasta?". Only s7d and s8d need reasoning. NOTES.md §9 asks the student to choose the model without being told. Fix: in s8 merge a–c into "kuinka korkealle pallo nousisi ilman ilmanvastusta?" and keep d. In s7 start from the mass question (d) and ask for the energy balance as one part.

**Minor**
2. s3a discloses its result in the prompt (target: s3 a): "Perustele, miksi pisteisiin ei sovi suora." The student never tests the straight line. Fix: "Sopiiko pisteisiin suora? Perustele."
3. s4 text gives away the assumption the rubric awards a point for: "ne eivät vielä käy nimellisteholla tuulen nopeudella 9 m/s", against criterion assumptions in s4a ("nimellistehon yläpuolella ... kuutiolaki ei päde"). Fix: drop the sentence from the text and let the student name the condition.
4. s5b criterion `uncertainty` (target: s5 b): its detail describes a systematic trend ("Ero on systemaattinen: liikemäärä pieneni joka kerta ..."), not an uncertainty estimate as the shared key "Mittauksen epävarmuus on arvioitu" says. Fix: use error_sources for it, or ask for a rough uncertainty of p.
5. The aineisto task (inquiry.json, Tutki) asks for all three collisions but checks only the tarranauha percentage (41,66 %). The finding that the spring bumper is almost elastic, which the teacher plan builds on, is never tested. Fix: a second short check, for example "Missä törmäyksessä liike-energia säilyi parhaiten?"
6. Tutki has no committed prediction before the table. The six "Ennusta" tasks are a retrieval test, not a prediction the data can refute. Fix: one prediction "Missä puskurissa liike-energiaa katoaa eniten?" before the data.
7. Workload: eight tasks, 124 points, with no core tasks marked. The plan sends most of them home and the 75 minutes are tight (35–55 min: four choices and four calculations). Fix: mark s7 or s8 as optional in teacher.md.
8. Four tasks are energy balances with a resistive force (s1, s2, s7, s8d), and the only graph work is in s3. Variety is acceptable, but two of them could be traded for a collision or impulse task.
9. Unit.md "Yleisiä virheitä" last item "Liikemäärän säilyminen ilman ehtoa. Kerro, miksi ..." is an instruction, not a described mistake. Fix: "Säilyminen todetaan perustelematta; ehto on kirjoitettava näkyviin."

## Checked
- Recomputed from the data: s1 (26,6 m/s; -19,7 kJ; 48,1 N; 769 N), s2 (μ = 0,01015; 0,57 m/s; 85 %; 1,63 m), s3 (linearisation 0,86 s, 6,25 m/s², 85,6 m), s4 (3,375; 9,5 MW; 4/3), s5 (-6,3 %; the trend -12 % to -3 % matches a constant resistance of about 0,01 m/s²), s6 (3,43; 2,61; 4926 J; 916 kN; 7,1 K), s7, s8 (5,4 N s; 12,6 m/s; 33,9 J; 8,04 m; -6,5 J), and the aineisto data (p within 2 %, 2 %, 25 % and 41,7 %). Point sums match the parts (15/15/20/15/15/15/15/14 = 124).
- Hints are three-step and stay behind the task. Mistake values are real slips with feedback that repairs them. Solutions have all seven stages and a reasonableness check.
- s3 and s5 are real independent application: linearisation, report assessment, experiment design. s4 assesses claims with numbers. s6 joins FY3 heat.
- Choice feedback in inquiry.json names the misconception and the chapter. The exit ticket and checks fit the course.
- Not verified: the s7 and s8 figures (not in the packet; hints name the bars by colour, "vihreän palkin", and whether the bars carry labels cannot be seen). The file `docs/coverage/FY9.md` does not exist, so the coverage gaps could not be judged.

## Scores
- 2 Conceptual clarity: 4
- 3 Pedagogical effectiveness: 4
- 4 Exercise quality and variety: 4
- 5 YO examination readiness: 4
- 6 Experimental reasoning and data analysis: 5
- 10 Accessibility (phone use of tasks): not assessed from the packet
