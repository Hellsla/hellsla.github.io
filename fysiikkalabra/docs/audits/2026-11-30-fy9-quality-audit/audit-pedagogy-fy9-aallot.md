VERDICT: PASS
CONTENT-HASH: ec8da88d3fa0d031
(units.py hash fy9-aallot, as in the packet; practice.py hash returns the empty-input hash e3b0c44298fc1c14 for the unit, so it was not used.)

Mode: audit (full), FY9 exam-review unit. Judged from the packet text only; figures (fy5-10/yt-kuvaaja, fy5-12/ruudukko-tehtava, fy5-13/kuvio-tehtava, SVGs) are omitted from the packet and not judged. I recomputed every numeric answer, mistake value, rubric sum and the 120-point total: all agree.

## Critical
None.

## Major
1. Cross-unit duplicate task. Target: fy9-aallot-s3 "Heilurin jaksonaika ja putoamiskiihtyvyys" vs fy9-koe-s2 "Heiluri ja putoamiskiihtyvyys".
   Evidence: both use L = 0,200 / 0,350 / 0,500 / 0,650 / 0,800 / 0,950 m, t10 about 9,3 to 19,8 s, the same chain (T = t10/10, T^2 against l, slope 4pi^2/g, intercept about 0,06 s^2) and the same lesson (length measured "kuulan yläpintaan", offset of about 1,5 cm is a systematic error). A student doing both FY9 units meets one task twice, and the variety criterion of NOTES.md §9 fails across the course.
   Fix: keep one. In aallot, vary it (a spring-mass T^2 against m with a mass-of-spring offset, or a standing-wave f against 1/L), or drop it and leave the pendulum to fy9-koe.

## Minor
1. Redundant concept checks. Target: inquiry.json lt-4 vs tarkistus-1; lt-5 vs kaksi-konetta vs s4 a vs konsertti.
   Evidence: lt-4 "puolen aallonpituuden verran kauempana ... Heikon äänen" and tarkistus-1 "matkaero 0,85 m ... on puolet aallonpituudesta" are the same item with different numbers, and the exit check repeats the opening prediction. lt-5 ("80 dB, toinen leikkuri"), kaksi-konetta ("88 dB, 3 dB") and the two point-source level tasks (konsertti 104 dB at 20 m; s4 a 106 dB at 20 m) cover the same two ideas. teacher.md calls the repeat deliberate, but a 75-minute hour carries it as workload.
   Fix: let tarkistus-1 use a different condition (maximum, for example Δs = 2λ with a phase shift, or a frequency change), and merge or drop one of konsertti / s4 a.
2. lt-3 answers the hook. Target: lt-3 feedback "Taajuus ... Vedessä aallonpituus on pidempi". Students who commit in lt-3 get the hook's answer before the Pohdinta question is closed. Acceptable for a review unit; keep the hook open for the pair discussion (teacher.md already does this).
3. tarkistus-3 prompt "Toisen jaksonaika kasvaa, toisen ei muutu" gives the claim that criterion 1 awards a point for stating. Fix: ask "Muuttuuko kummankin jaksonaika?" so the verdict is the student's.
4. The step v = f·lambda recurs as an easy sub-part in s1 a, s2 a, s7 b, s8 b and poiju (2 to 3 points each); the rising demand is carried by few parts. s7 (12 p) and s8 (13 p) are light for YO Osa II (grid reading, v = f·lambda, one f_n). Fix: add an interpretation part (for example the position of the next maximum on the line between the speakers in s7; the effect of doubling the tension in s8).
5. s1 data are inconsistent between parts: a "kieli soi perustaajuudellaan 110,0 Hz", c "Mikä oli kielen taajuus ennen kiristämistä" = 108,5 Hz. The task text only hints via "kireys pysyy samana a- ja b-kohdassa". Fix: say in the text that in c the string has first drifted out of tune.
6. lt-6 "ajaa suoraan kohti ... ohittaa hänet" is geometrically ambiguous (head-on passing through the listener vs. passing at the side); with a side offset the pitch falls continuously, not as a step. Fix: "ajaa katua pitkin, kuulija seisoo kaukana kadun suunnasta" is one option, or state that the car moves along the line to the listener.
7. s4 b: the 2 m fence matters for a person behind it, but the houses are 400 m away, so the claim "aidan taakse" and the housing question are not the same situation. Fix: ask about the festival area behind the fence or move the fence near the houses.
8. aineisto (Kaksi pahviputkea) asks only the number for B; the identification and the uncertainty (spread of f_n/n) are in the model answer but not asked. Fix: add a short explain item "Mikä putki oli suljettu? Perustele taajuussuhteilla."
9. teacher.md: "neljä laskua" for the 35 to 55 min block (plus four choices) is not realistic at the stated about 6 minutes per pair of choices; the slow-group plan (two tasks) is the real plan. State the real expected count.

## Checked
Prerequisites in "prior" match each lt item; every distractor in lt-1 to lt-6 and the Sovella choices names one misconception and the feedback repairs it (for example lt-6 option 1: pitch depends on speed, not distance). Rubric points sum to the stated part and task points for all eight tasks (15, 15, 20, 15, 15, 15, 12, 13 = 120, the YO split in teacher.md). Data are labelled "Keksitty esimerkki". Solutions follow the seven steps, symbolic before numeric. Finnish is idiomatic; numbers carry LaTeX units.

## Scores
2 Conceptual clarity: 4 (the opening question is answered by mechanism: f from source, v from medium; one hook figure not judged)
3 Pedagogical effectiveness: 4 (six diagnostic predictions and the tube data act as inquiry; no simulation; exit check repeats lt-4)
4 Exercise quality and variety: 3 (the duplicate pendulum task across units, repeated dB and interference items; s7 and s8 light)
5 YO readiness: 4 (original multi-part tasks with fair rubrics; transfer in s2, s4, s5, s6)
6 Experimental reasoning: 5 (s3 offset and linearisation, s5 uncertainty and redesign, sources labelled)
