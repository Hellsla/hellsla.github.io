VERDICT: FAIL
CONTENT-HASH: 646f9f262a60284f

## Blocking
- solutions.md:184 (L2-07, a line of this delta) — B: "A is ahead the whole time, because B starts from the same place but is slower at first" and "when B is faster, the distance decreases" hold only until B catches up. With the task's own data 12.0·t = ½·2.0·t² gives t = 12 s; after that B is ahead and the distance grows without limit. Being slower at first does not make A stay ahead: the lesson teaches the opposite (the overtaking at t = 2v/a). The table ends at 10 s, but the text does not say that it speaks only of that time — e.g. "During the time of the table, 0–10 s, A is ahead: B starts from the same place but is slower at first, and it has not yet caught up at 10 s (A 120 m, B 100 m)."

## Polish
- exercises.json:65 (L1-06) — "A meeting can be seen only from a (t,x) graph" is stricter than the solution, which also allows comparing the position functions — "The intersection is a meeting only in a (t,x) graph".
- solutions.md:29 (L1-03) — "In accelerated motion the average velocity is half of the final velocity" holds for uniform acceleration from rest, as here (C) — add "from rest".

## Checked
- Delta, L2-07: the greatest distance 36 m at 6.0 s is right within the table; 32 m at 4.0 and 8.0 s. The sentence had the same gap before the rewording; my earlier reports missed it.
- Delta, L3-04: "difference between the distances travelled" and the sum of gap and lengths, 27 m, are right; 6.0 s, 147 m, 267 m, 29 m/s; closing speed 49 m/s, 33 : 49 = 0.67 s.
- All 18 numeric answers recomputed with own formulas; all agree with exercises.json and answers.py.
- Also read outside the delta: all task texts, options, feedback and solutions.
- Figures judged from their descriptions and code, not looked at as pictures.
- The packet's exercise brief is empty (the lesson sections were not extracted).
- Hash the same at the start and the end.
