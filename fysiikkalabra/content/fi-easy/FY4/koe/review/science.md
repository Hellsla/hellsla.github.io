VERDICT: PASS
CONTENT-HASH: ea3a0d1b18152fb5

## Blocking
None.

## Polish
- fy4-k3 c and d solutions: the original's "lähtökitka" is written as "jonka lepokitka voi enintään antaa" and "lepokitkan suurin arvo". The physics is right, but the term named in fy4-k1 f is not used again. Prefer "lähtökitka".
- fy4-k3 a solution: "Kitka vastustaa tätä liukumista" (original: liukumistaipumusta). The crate does not slide; "Kitka estää tämän liukumisen" is exact.
- fy4-k1 j: "keskimääräisen voiman" now shares its wording with the correct option, a small cue. Acceptable.
- fy4-k7 text: "pään muotoiseen painoon" uses "paino" for an object, although paino is a force in this exam. Use "kappaleeseen".
- fy4-k4 text and c rubric: a body passes through a light gate ("läpi"), not past it ("ohi").
- fy4-k7 c: "vaikuttaa päämalliin kypärästä" is unclear; "Kuinka suurella keskimääräisellä voimalla kypärä vaikuttaa päämalliin" keeps the meaning.

## Checked
- Delta review of one approved correction (B 535), fy4-k6 b model answer: "noin hetkestä 0,33 s alkaen" is now "0,34 s". The version at HEAD hashes to 79d5ec3f18be64e4, the version passed earlier, and the diff shows only this number changed.
- Recomputed: the straight line from 1100 N (0,30 s) to 600 N (0,35 s) crosses 687 N at 0,341 s. The smooth curve drawn in the solution figure crosses the weight line at about 0,342 s. Both round to 0,34 s.
- The notation `$0{,}34\,\text{s}$` is right, and the Finnish and English versions have the same value.
- No other mention of the crossing time in tasks.json, the criteria, answers.py, the figure or the common mistakes, so nothing contradicts it. The other 0,34 values in fy4-k6 are heights in metres.
- Recomputed fy4-k6 c and d from the table: area 447 N·s, v = 2,46 m/s, h = 0,31 m; they do not use the crossing time.
- The findings of the earlier full review of the other tasks stand; they were not reviewed again.
- practice.py check FY4/koe: OK in all three languages. Hash the same at the start and the end.
