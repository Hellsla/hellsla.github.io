VERDICT: PASS
CONTENT-HASH: 251ddf310ca486ce

## Blocking

## Polish
- content/fi/FY1/fy1-6/exercises/solutions.md:99 (L3-01, Sijoitus) — the Kaava step ends in $g\,(t_1 - t_2)$, but the substitution computes $v_1$ and $v_2$ separately and never uses that form — substitute into it: $9{,}81\,\text{m/s}^2 \cdot (2{,}0 - 1{,}5)\,\text{s}$; the separate speeds could serve as the check.
- content/fi/FY1/fy1-6/exercises/solutions.md:101 (L3-01, Järkevyys) — repeats the same calculation $g \cdot 0{,}50\,\text{s}$ instead of testing it independently; the two speeds $19{,}6$ and $14{,}7\,\text{m/s}$ would be a real check.

## Checked
- Delta review: only the changed tasks L1-09 and L3-01 were judged; the other tasks are as in the version passed earlier.
- L1-09 recomputed: $4{,}0/1{,}622 = 2{,}466\,\text{s}$; exercises.json, answers.py and the solution agree. The rounded answer 2,5 s is 1,4 % off, inside the 4 % tolerance.
- L1-09: from rest and no air resistance are stated; the Moon value is named with its table; using 1,62 also stays inside the tolerance.
- L1-09 reasonableness: $1{,}6\,\text{m/s}$ per second for 2,5 s gives about 4 m/s, correct.
- L3-01 recomputed: $9{,}81 \cdot 2{,}0 - 9{,}81 \cdot 1{,}5 = 4{,}905\,\text{m/s}$; all three files agree. 4,9 m/s is 0,1 % off, inside the 2 % tolerance.
- L3-01: the lighter ball leaves first, so it is the faster one, as the task says; the difference stays constant while both fall, and the reason given (constant time difference, same $g$ regardless of mass) is right.
- L3-01: vacuum and rest are stated, both questions are answered, and it needs only $v = g\,t$ from the lesson.
- Units, signs and two significant figures fit the data in both tasks.
- The four option figures of L1-06 changed only in approval status; their descriptions match their code (which body is on the ground or in the air).
