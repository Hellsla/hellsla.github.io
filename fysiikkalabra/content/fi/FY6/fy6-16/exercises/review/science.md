VERDICT: PASS
CONTENT-HASH: 0bb3513781b9c15f

## Blocking
- none

## Polish
- content/fi/FY6/fy6-16/exercises/exercises.json:206 (fy6-16-L2-06, value 8.108) — the hint speaks of one point that does not hold, the task of two errors — "Etsi hänen päättelystään kaksi kohtaa, jotka eivät pidä".

## Checked
- Hash 0bb3513781b9c15f at start and end.
- Scope: only commit 91f30cc2 (the `mistakes` hints, the L2-03 key and tolerance). The other differences in the packet come from the base pull request, which another session reviews; not judged here.
- All 14 tasks with hints recomputed in one script from the task data: the right answer agrees with the key, and every hint value is what the described error gives.
- No hint window reaches the right answer or the "Lähellä" band; en and fi-easy have the same values.
- L2-03: limit 25 A − 13,04 A = 11,96 A. Key 11,48 with tolerance 0.042: flJudge accepts 11; 11,5; 11,96 and rejects 12 A ("Lähellä – tarkista pyöristys"), 13 A and 13,04 A. The solution (11 A, rounded down) and answers.py agree; the 13,04 hint window starts at 12,49 A.
- L2-02: 9,783, 8,804 and 18,12 h are no efficiency, efficiency multiplied, and the whole 60 kWh; each hint names the right one.
- L3-01: 45 € is 10 % of 3000 kWh; L3-02: 256 % is the ratio, 60 % the growth of the current.
