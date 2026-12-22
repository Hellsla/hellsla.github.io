VERDICT: PASS
CONTENT-HASH: 251ddf310ca486ce

## Blocking

## Polish
- exercises.json fy1-6-L3-01 — the comparison has no "kuin" part. Write: "Kuinka paljon suurempi kevyemmän pallon nopeus on kuin raskaamman, kun raskaampi on pudonnut $1{,}5\,\text{s}$?"
- exercises.json fy1-6-L3-01 — "Muuttuuko ero pudotuksen jatkuessa?" can be answered with yes or no, and the number field does not check it. Add: "Perustele."
- solutions.md fy1-6-L3-01 Järkevyys — "ero säilyy sellaisena, joka se oli raskaamman lähtiessä" is ungrammatical. Write: "ero säilyy samana kuin se oli raskaamman lähtiessä".
- exercises.json fy1-6-L1-09 — solving $t = v/g$ is a rearrangement, which by the rubric is closer to level 2, and it is the same operation as fy1-6-L2-01. The MAFY lookup keeps it distinct and level counts stay met without it; keep, or move to level 2 later.

## Checked
- L1-09: situation first, question last; t = 4,0/1,622 = 2,466 s, answer 2,5 s inside tolerance; MAFY lookup and hint fit; solution complete with a sensible check.
- L3-01: combines mass independence with a time offset, a genuine level 3 task; no longer overlaps L2-08 (equal masses at the same time).
- L3-01: difference 4,905 m/s correct; the solution derives g(t1 − t2) symbolically and explains why the difference stays constant.
- answers.py changes match both tasks.
- Neither task repeats the worked example; only v = gt is needed.
- Captures of the changed tasks: nothing clipped, short calculation rows.
