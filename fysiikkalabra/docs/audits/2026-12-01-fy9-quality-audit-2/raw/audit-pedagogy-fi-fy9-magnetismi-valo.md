VERDICT: PASS
CONTENT-HASH: 601ff325f09a7007

Scope: unit fy9-magnetismi-valo (fi), full audit from the pedagogy packet (figure bodies omitted, so figure legibility and figure-gives-answer were not judged; 360 px captures not opened). No Critical finding. Task numbers and answers I spot-checked are consistent (s1 e0 565,5 V and loss 0,225 %, siipi 0,391 V, Sirius 9925 K, ikkuna 3,42 m, öljy 580 nm, virhe-siirto 830 kW).

## Critical
None.

## Major

**M1. Tutki's reasoning is not acted on (inquiry.json `aineisto`).**
Evidence: "Pohdi ensin, miksi metalliputket hidastavat magneettia ... ja miksi rako muuttaa tuloksen. Vastaa alla kupariputken luvulla." The only graded item is the numeric power. The "why" and the slot are uncommitted and unchecked, and the text hands over the key inference ("putoaa lähes koko matkan tasaisella vauhdilla"). The six Ennusta questions are retrieval, so the unit has no prediction tied to the evidence.
Fix: before the number, add one committed choice or short explain: "Mitä tapahtuu raollisessa kupariputkessa?" with Lenz and eddy-current distractors. Keep the numeric part as the second step, and leave the constant-speed inference to the student.

**M2. Same symbol for two things in one formula block (unit.md `kaavat`).**
Evidence: "$n = \tfrac{c}{v}$ taitekerroin" and "$n = 0, 1, 2, \ldots$ kertaluku" in the same `missä` paragraph, and "$2nd$" with $k$ for the order. The inquiry and the tasks use $d\sin\theta = k\lambda$ (prior list, lt-6, s5), while the formula uses $d\sin\alpha = n\lambda$. Peak voltage appears as $u_0$ (formula), $e_0$ (tarkistus-1, s1) and $U_0$ (lue-kuvaaja).
Fix: state once in the `missä` text that the order is $k$ in exam answers, or align the inquiry and solutions to the MAFY symbols. Use one symbol for the peak voltage, or add "(MAFY: $u_0$)" where $e_0$ appears.

## Minor

- **m1. Over-long paragraphs (unit.md).** The `missä` paragraphs after the Magneettikenttä, Induktio and Valo formulas are about 110–190 words (Valo is the longest, with the thin-film rule inside). The house limit is about 120. Fix: split off the thin-film rule and the transformer remark into short own paragraphs.
- **m2. lt-5 gives the critical angle.** Evidence: "joten rajakulma on noin $41^\circ$". The question then reduces to comparing 50° with 41°, and the sin α₂ > 1 reasoning is not tested. Fix: give only $n = 1{,}52$ and ask for the outcome.
- **m3. virhe-siirto: the correct option is the only one with a full reason.** The "Siirtojännite ei ole johdon yli; ensin lasketaan virta" option is much longer than the distractors, so the answer can be picked from its form. Fix: balance the lengths and give each distractor a plausible rationale.
- **m4. Workload.** Nine long tasks with 137 points, mostly 15 points, go to homework after a 75-minute lesson. The teacher plan handles this (a 10-minute start, "kaksi tai kolme kerrallaan"), but the pages show no pacing. Keep the plan in teacher.md and do not add tasks.
- **m5. s1 and s2 are directed chains.** Evidence: s1 "tarkastellaan yksinkertaisessa mallissa: yksi käämi pyörii"; part b names "muuntajalla". Model choice is weak, and the hints give the formulas. s3, s5 and s8 (data, report evaluation, fit reading) carry the transfer. Fix: in s1 drop the model sentence and let the student name the model in a.
- **m6. s7 depends on a live English web page.** No fallback if the page changes. Fix: add a one-line quoted extract in the source note.
- **m7. `aineisto` solution can confuse.** "Alumiiniputkessa teho ... suurempi, koska sama energia muuttuu lyhyemmässä ajassa", directly after "kupari jarruttaa voimakkaammin". Fix: add a sentence that the force equals $mg$ in both tubes and that only the speed differs, so the braking strength shows in the speed.
- **m8. s1 precision.** The criterion says $e_0 \approx 565\,\text{V}$ and then $570\,\text{V}$ in the precision row. Use one figure.
- **m9. Coverage.** Polarisation and the force on a current-carrying conductor appear only in inquiry checks, not in the Sovella set. I did not read `docs/coverage/FY9` or the coverage file, because the packet does not carry it.

## Checked
Prior list (five items) aligns with the retrieval questions. Each wrong option in lt-1…6 has misconception-based feedback that repairs the idea. tarkistus-3 explain criteria are observable and match the question. The tasks have varied sources (an example, CERN statistics, a report to evaluate, graph reading). Hints are opt-in. Mistake values match the computed wrong answers. Solutions follow the seven steps. Finnish is clear and the chapter-name references are correct.

## Scores
- 2 Conceptual clarity: 4 (M2 notation clash)
- 3 Pedagogical effectiveness: 4 (M1; otherwise a retrieval, evidence, model, transfer path)
- 4 Exercise quality and variety: 4 (m5, m9)
- 5 YO readiness: 5 (Osa II/III point split, rubric keys, a report to evaluate)
- 6 Experimental reasoning and data analysis: 4 (the s3 linearisation and s5 report are strong; the `aineisto` experiment is weak, M1)
- 10 Phone use of tasks (pedagogy view): 4 (not tested from captures)
