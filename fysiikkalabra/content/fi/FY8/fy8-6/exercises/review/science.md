VERDICT: PASS
CONTENT-HASH: dc18568ac6652a0b

## Blocking

## Polish
- lessons/FY8/fy8-6/answers.py:25 — the comment still ends "-> 0,0625 eV" while the shown answer is 0,06 eV — update the comment when the file is next edited.

## Checked
- Hash dc18568ac6652a0b at the start and the end. Judged: the diff (L2-07 tolerance and answer text), and the five `mistakes`, which my previous narrow report did not cover.
- L2-07 recomputed: hc/e (1/620 nm - 1/640 nm) = 0.0625 eV. Wavelengths off by 0.5 nm in opposite directions give 0.0594 and 0.0656 eV, so "0,059…0,066 eV" and one significant figure (0,06 eV) are right.
- Tolerance 0.05 run through `flJudge` (templates/virhe.js): 0,06, 0,0625 and 0,063 are accepted, 0,05 and 0,07 are not. The old 0.03 did not by itself accept the shown answer 0,06 (4 % from 0.0625).
- L2-07 Sijoitus, Vastaus, Järkevyys, exercises.json and answers.py agree.
- Mistake values recomputed: L1-01 1.95 (eV); L1-04 hc/1.42 in nm = 1.399e-16; L1-05 4.10e-15/e = 25 593; L2-04 hc/(e x 110 nm) = 11.27 eV; L3-03 15 mW/20 mA = 75 %. Each feedback names the error that gives its number, and none gives the answer away.
- `flJudge` answers "no" for all five, so each feedback can show.
- The answers of those tasks recomputed: 3.124e-19 J, 873.2 nm, 6.568e-34 J s, 0.5413 eV, 22.08 %.
