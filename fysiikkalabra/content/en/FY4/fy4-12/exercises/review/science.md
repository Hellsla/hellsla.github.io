VERDICT: PASS
CONTENT-HASH: 5b32c5f709af1321

## Blocking

## Polish
- solutions.md:184 (L2-07) — "because B … is slower at first" is not alone the reason that A is still ahead at 10 s — add "and has not yet caught up at 10 s (A 120 m, B 100 m)".
- exercises.json:65 (L1-06) — "A meeting can be seen only from a (t,x) graph" is stricter than the solution, which also allows comparing the position functions — "The intersection is a meeting only in a (t,x) graph".
- solutions.md:29 (L1-03) — "In accelerated motion the average velocity is half of the final velocity" holds for uniform acceleration from rest, as here (C) — add "from rest".

## Checked
- Scope of this check: only the change since my FAIL (hash 646f9f262a60284f) was read, one sentence in solutions.md, L2-07; git shows no other change to the set.
- L2-07, the blocking item: fixed. "A is ahead during the whole time of the table" now limits the claim to 0–10 s.
- Recomputed 12.0·t − ½·2.0·t² for L2-07: 0, 20, 32, 36, 32, 20 m at 0, 2, 4, 6, 8, 10 s; B catches up only at 12 s, outside the table. The distance does decrease from 6 s to 10 s.
- The changed sentence agrees with the rest of the L2-07 solution, the task text and the answer 36 m at 6.0 s.
- Not repeated now, from the FAIL report: all 18 numeric answers recomputed; all task texts, options, feedback and solutions read; the L3-04 delta judged right.
- The figures were then judged from descriptions and code, not looked at as pictures; not looked at now either.
- The two last Polish items are repeated from the FAIL report; their lines are unchanged.
- Hash the same at the start and the end.
