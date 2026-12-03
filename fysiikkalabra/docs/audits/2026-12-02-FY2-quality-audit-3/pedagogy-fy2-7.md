# Pedagogy audit: fy2-7 Energian siirtäminen: sähkö ja lämpö (full, round 1)
CONTENT-HASH: bf95125481c53fd0
Audit only; no gate verdict. Nothing found is Critical.

## Critical
None.

## Major
1. **Evidence for Ennuste 2 is only in the optional box** (`inquiry.json` `jannite`, `sahko`, `johtopaatos`). The 390 px Tutki capture shows the voltage table and the conclusion inside "Lisää tutkittavaa · 3 tehtävää". The core Tutki task is `kl` (district heat 9,2 %), which says nothing about why voltage is high. The chapter's Miksi question and its key prediction are left without refuting evidence on the core path; `reflect` is optional too. Fix: make `jannite` core.
2. **"sisäenergiaksi" is used unexplained in an FY2 lesson.** Quote: "muuttuu johtimissa ja muissa laitteissa sisäenergiaksi, joka siirtyy lämpönä" (Siirtohäviö), and the correct options of `check-c2` and L1-06 require it. The packet's scope note says FY2 has no internal energy (FY3), and CLAUDE.md says FY2 keeps MAOL's "lämpöenergia". The student gets no definition. Fix: define it in one line or use "lämpöenergia".
3. **L2-10 (Fingrid) is not supported by the lesson.** Parts c) and d) ask about grid balancing, imports/exports and the annual production mix; the lesson teaches none of them. Only b) is checked (answer 11,6 GWh), and the solution cites Fingrid values at 1:00 and 10:00 that the task does not show. It is also a four-part task at level 2 (level-3 demand).

## Minor
- `lesson.md` and `sahko` table: "Lähtö 83 TWh" is consumption (it includes the losses), and "3 TWh" gives 3,6 %, not the 4 % shown. The text admits the approximation; the table does not. "Lähes samat" (3 vs 3,3) is a rounding artefact.
- Exit ticket repeats Ennuste 2 almost word for word (recall only). Tarkistus-1 and check-c2: the correct option is the longest and the only one that matches the model answer.
- Ennuste 1 asks about "verkkoon syötetystä" energy, but the statistic is a share of consumption.
- L1-01 repeats the worked example's model (x·0,96); L1-01 and L1-04 are the same task with energy swapped for power. Level 1 has 9 tasks, mostly one pattern.
- L1-06 distractor "korkea jännite lisää tuotettua energiaa" is implausible and teaches little.

## Strengths (verified)
- Sequence phenomenon, retrieval, 2 predictions, data tables, conclusion, theory, 7-stage example, error item and checks is complete. The error-spotting item and every wrong option's feedback repair the misconception (energy "katoaa", % taken from the delivered energy, % subtracted as MWh).
- The Sankey figure (fig-5 capture) is legible at 390 px, its description carries the numbers, and it is needed for L1-02 and L2-09.
- The data tasks have real sources and years. L3-05 (p ∝ P) is consistent with the I²R hint.

## Checked
Packet in full (lesson, inquiry.json, exercises, solutions, exit ticket); captures fy2-7-fig-5-390, stage-tutki-390-1 and -3. The rest of the capture list and 1280 px I did not open. The hash was the same at the start and end.

## Scores
- 2 Conceptual clarity: 4. Misconceptions are named and repaired; "sisäenergia" is undefined.
- 3 Pedagogical effectiveness: 4. The structure is strong; the core Tutki lacks the voltage evidence.
- 4 Exercise quality and variety: 4 (see the exercise audit).
- 5 YO readiness: 4. Data and reasoning tasks are present; sig-fig reasoning is explicit.
- 6 Experimental reasoning/data: 3. Ennuste 2 cannot be tested on the core path; table 3 TWh/4 % rounding.
- 10 Accessibility (pedagogy part): 4. The figures have descriptions, and the phone capture is usable.
