VERDICT: PASS
CONTENT-HASH: dc18568ac6652a0b

## Blocking

## Polish
- lessons/FY8/fy8-6/answers.py:25 — the comment still ends "-> 0,0625 eV" while the shown answer is 0,06 eV — update the comment when the file is next edited.

## Checked
- Read (Finnish): the diff since the passed version; task text, answer, `mistakes` and full solution of L1-01, L1-04, L1-05, L2-04 and L3-03; task and solution of L2-07 and L3-04; answers.py. The other tasks are unchanged and were not read again.
- L2-07 recomputed: hc/e (1/620 nm - 1/640 nm) = 0.0625 eV. Wavelengths off by 0.5 nm in opposite directions give 0.0594 and 0.0656 eV, so "0,059…0,066 eV" and one significant figure (0,06 eV) are right.
- Tolerance 0.05 run through `flJudge` (templates/virhe.js): 0,06, 0,0625 and 0,063 are accepted, 0,05 and 0,07 are not. The old 0.03 did not by itself accept the shown answer 0,06 (4 % from 0.0625).
- L2-07 Sijoitus, Vastaus, Järkevyys, exercises.json and answers.py agree.
- Mistake values recomputed: L1-01 1.95 (eV); L1-04 hc/1.42 in nm = 1.399e-16; L1-05 4.10e-15/e = 25 593; L2-04 hc/(e x 110 nm) = 11.27 eV; L3-03 15 mW/20 mA = 75 %. Each feedback names the error that gives its number, and none gives the answer away.
- `flJudge` answers "no" for all five, so each feedback can show.
- The answers of those tasks recomputed: 3.124e-19 J, 873.2 nm, 6.568e-34 J s, 0.5413 eV, 22.08 %; the solutions reach the same values.
