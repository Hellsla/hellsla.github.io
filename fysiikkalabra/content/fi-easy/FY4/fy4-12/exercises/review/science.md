VERDICT: PASS
CONTENT-HASH: f9d7d6bb92661ac0

## Blocking

## Polish
- solutions.md:174 (L2-07) — "B lähtee samasta paikasta hitaampana, joten A on edellä" is not alone the reason that A is still ahead at 10 s — add "B ei ole vielä hetkellä 10 s saavuttanut A:ta (A 120 m, B 100 m)".
- exercises.json:65 (L1-06) — "Kohtaamisen näkee vain (t,x)-kuvaajasta" is stricter than the solution, which also allows comparing the position functions — "Leikkauspiste on kohtaaminen vain (t,x)-kuvaajassa".
- solutions.md:29 (L1-03) — "Kiihtyvässä liikkeessä keskinopeus on puolet loppunopeudesta" holds for uniform acceleration from rest, as here (C) — add "levosta tasaisesti".
- solutions.md:231 (L3-05) — "Lopuksi auton nopeus verrataan" — "auton nopeutta verrataan".

## Checked
- Scope of this check: only the changes since my FAIL (hash 9ddd9b8c92d95201) were read, one sentence in exercises.json (L1-06) and one in solutions.md (L2-07); git shows no other change to the set.
- L1-06, the first blocking item: fixed. "Paikat voivat silti olla eri" agrees with the correct option and the model answer; the option is still wrong and its feedback right.
- L2-07, the second blocking item: fixed. "A on edellä koko taulukon ajan" limits the claim to 0–10 s.
- Recomputed 12,0·t − ½·2,0·t² for L2-07: 0, 20, 32, 36, 32, 20 m at 0, 2, 4, 6, 8, 10 s; B catches up only at 12 s, outside the table. The answer 36 m at 6,0 s holds.
- Not repeated now, from the FAIL report: all 18 numeric answers recomputed; numbers compared with the English set; all task texts, options and feedback read, but part of the solution lines only by comparing numbers.
- The figures were then judged from descriptions and code, not looked at as pictures; not looked at now either.
- The two last Polish items are repeated from the FAIL report, not read again.
- Hash the same at the start and the end.
