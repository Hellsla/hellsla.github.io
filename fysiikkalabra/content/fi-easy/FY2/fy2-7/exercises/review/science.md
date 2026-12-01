VERDICT: PASS
CONTENT-HASH: fdb80f05d22b84c9

## Blocking

## Polish

## Checked
- Hash fdb80f05d22b84c9 at the start and at the end. Delta: exercises.json (L2-06, L2-10, L3-04), solutions.md (L2-05, L2-06, L3-04, L2-10), an answers.py comment.
- L2-05: the previous Blocking item is fixed. "Lämmön tarve pienenee keväällä" gives why the energy fed in falls; the hot pipes and cold ground now explain only why the loss falls less (≈ 35 % vs ≈ 48 %). Recomputed 390/820 = 47,6 % and 26/75 = 34,7 %.
- L2-06: "idealisoidut mallin mukaiset häviötehon arvot" and "kääntäen verrannollinen jännitteen neliöön" agree with the table (exactly ∝ 1/U² for the same line and power). 0,25/4 = 0,0625 → 0,063 MW.
- L3-04: the task states the assumption (loss 9,0 % of the energy sent also after the improvement) that 6,0 MWh / 0,910 = 6,59 → 6,6 MWh needs; the caveat about a real pipe's loss is correct.
- L2-10: parts a–c consistent in task, Kysytty, Kaava, Sijoitus, Vastaus and answers.py comment; no leftover "d)". Recomputed 262 MW, 52 MW = 0,45 % of consumption, 2,3 %, wind 0,491, nuclear 0,229, E = 11,603 → 11,6 GWh.
- answers.py runs; L2-10 11,603 (box 11,6 GWh, tol 0,02), L2-06 0,0625, L3-04 6,593. No answer, unit or tolerance changed.
