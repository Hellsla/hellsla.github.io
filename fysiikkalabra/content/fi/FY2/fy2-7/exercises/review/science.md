VERDICT: PASS
CONTENT-HASH: d6e6786768630175

## Blocking

## Polish

## Checked
- Hash d6e6786768630175 at the start and at the end. Delta: exercises.json (L2-06, L2-10, L3-04), solutions.md (L2-05, L2-06, L3-04, L2-10), an answers.py comment.
- L2-05 Selitys: the previous Blocking item is fixed. The cause now sits in its own sentence: the energy fed in falls because the heat demand falls; the loss falls less (≈ 35 % vs ≈ 48 %) because the pipes stay hot and the ground cold. Recomputed 390/820 = 47,6 % and 26/75 = 34,7 %.
- L2-06: "idealisoidut mallin mukaiset häviötehon arvot" in the task and "kääntäen verrannollinen jännitteen neliöön" in the solution agree with the table (16 / 4,0 / 1,0 / 0,25 MW, exactly ∝ 1/U² for the same line and power). 0,25/4 = 0,0625 → 0,063 MW.
- L3-04: the task now states the assumption (loss 9,0 % of the energy sent also after the improvement) that the computation 6,0 MWh / 0,910 = 6,59 → 6,6 MWh needs; the solution's caveat about real pipe losses is correct.
- L2-10: parts a–c consistent in task, Kysytty, Kaava, Sijoitus, Vastaus and the answers.py comment; no leftover "d)". Recomputed 11 603 − 11 341 = 262 MW, 262 − 210 = 52 MW = 0,45 % of consumption, 262/11 341 = 2,3 %, wind 0,491, nuclear 0,229, E = 11,603 → 11,6 GWh.
- answers.py runs; L2-10 11,603 (box 11,6 GWh, tol 0,02), L2-06 0,0625, L3-04 6,593. No answer, unit or tolerance changed.
