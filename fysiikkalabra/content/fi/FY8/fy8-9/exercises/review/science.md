VERDICT: PASS
CONTENT-HASH: e0737022afb201e7

## Blocking

## Polish
- exercises/solutions.md (fy8-9-L3-04, Vastaus) — "noin 2,7 d" gives no rounding reason. — Add "kaksi merkitsevää numeroa, koska eri pisteparit antavat 2,6–2,9 d".

## Checked
- Hash e0737022afb201e7 at the start and the end.
- L3-04 recomputed: 96 h and 168 h give 64,39 h = 2,683 d (2,7 ✓). A fit to ln A over 96–168 h gives 2,67 d.
- Tolerance 7 % accepts 2,51–2,89 d. Every pair of the points from 48 h on falls inside it (2,55–2,87 d), so any reasonable late pair is accepted.
- L2-08: 40/30 half-lives give 39,7 % and T = 30,1 a gives 39,8 %; both round to 40 %, so the new rounding reason is sound.
- The shorter captions lose nothing: the counting time 10 s stays in the task texts, and in the column headers of both sample tables.
- answers.py agrees.
