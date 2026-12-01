VERDICT: PASS
CONTENT-HASH: bf95125481c53fd0

Audit (full), science reviewer, lesson fy2-7 *Energian siirtäminen: sähkö ja lämpö* (fi). Every number in lesson.md, inquiry.json and lesson-answers.py was recomputed by my own script (/tmp/claude-0/audit/fy27.py). All of them agree.

## Blocking
(none: no Critical or Major finding)

## Polish
- [Minor] lesson.md:159: "Kaukolämmön häviö on suhteessa suurempi, koska kuuma vesi on ympäristöä selvästi lämpimämpää". This gives the district-heating mechanism (temperature difference along the whole pipe) as the reason for the *comparison* with the grid, but the grid's loss has a different mechanism (current heating the conductors). The comparison itself is not explained. This is category C and leaves no wrong picture. Optional fix: "… koska putkista karkaa lämpöä koko ajan koko verkon pituudelta, myös silloin kun lämpöä kulutetaan vähän".
- [Minor] inquiry.json:335 (check-c2, correct option): "siirtyy lämpönä ympäröivään ilmaan". The theory (lesson.md:157) also counts losses in transformers and other devices, and underground cables give their heat to the ground. Suggested fix: "ympäristöön".
- [Minor] lessons/FY2/fy2-7/lesson-answers.py:35–36: `exit-1` (768 MWh) and `exit-3` (48 kWh) compute numbers for exit-ticket questions that no longer exist. exit-ticket.json has one qualitative question. Remove both entries so the answer file matches the text.
- [Minor] lesson.md:184, 189 and the Tiivistelmä: "osa energiasta muuttuu lämmöksi". This is allowed in FY2 (guardrails: FY2 keeps lämpöenergia), but the same paragraph block elsewhere uses the FY3 wording ("sisäenergiaksi, joka siirtyy lämpönä ympäristöön", lesson.md:157, 287). Not an error; consistency only.

## Checked
- Worked example: 0,910 · 245 = 222,95 → 223 MWh; loss 22,05 → 22 MWh. The significant-figure reasoning is right (9,0 % has two figures).
- Data: 36,0 − 32,7 = 3,3 TWh → 9,17 % → 9,2 %. The mistake value 10,1 % is 3,3/32,7. The grid figure 0,04 · 83 = 3,3 TWh ("noin 3 TWh"). 83/36 = 2,3 ("yli kaksi kertaa"). The sources are named with their year.
- Voltage table: it follows P_h ∝ 1/U² from 0,80 MW at 20 kV (110 kV gives 0,0264 → 0,026 MW, 400 kV gives 0,0020 MW). It is labelled as model values. The 8,0 % and 0,020 % figures in the feedback and the conclusion are right.
- Transfer task (battery): 1,8/12,0 = 15 %; the mistakes 85 % and 17,6 % check out. Check 3: 375/0,75 = 500 MWh; the mistakes 281 and 469 check out. The retrieval task (0,75) and Etsi virhe (480 MWh) are right.
- Every choice item has exactly one correct option. Each distractor's feedback states the actual mechanism (current heats the conductors; insulation slows heat flow; energy is conserved).
- The Sankey figure is to scale, as its description says: measured on fy2-7-sankey.webp, the arrow widths follow 96/4 and 91/9 (stroke ≈ 7 px).
- Scope: high voltage is explained qualitatively and without a P = UI formula, which suits FY2. Efficiency is computed for single devices, never as a chain product. Storage covers akku, pumppuvoimala and lämpövarasto, with correct energy forms.
- Grid voltages (110–400 kV, 20 kV, 0,4 kV, 230 V) and the description of how district heating circulates are correct.
- The hash was the same at the start and the end.

## Scores
| Dimension | Score | Reason |
|---|---|---|
| 1 Physics and mathematical correctness | 4 | Everything recomputes; only C-level imprecision (comparison mechanism, "ilmaan") |
| 6 Experimental reasoning (physics: models, data) | 4 | Real data with source and year, the model table labelled as such, the loss share computed from a difference and called an estimate; no uncertainty shown for the statistics |
