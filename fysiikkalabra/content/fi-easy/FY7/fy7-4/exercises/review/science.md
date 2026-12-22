VERDICT: PASS
CONTENT-HASH: dd862f8c34869c9e

## Blocking

## Polish
- exercises.json fy7-4-L3-03 — the solution now says the wire stays in place only if supports stop it moving sideways (the horizontal force is 3,5 times the weight), but the task text does not mention supports. The question asks only about carrying the weight, so the answer is unaffected — add "Tuet estävät lankaa liikkumasta sivulle." to the task.
- exercises.json fy7-4-L1-04 — still open: a power line normally carries alternating current, so 1,0 N is the force at the instant the current is 200 A — add "hetkellä, jolloin virta on $200\,\text{A}$" (C at this level, no wrong number).
- figures.py force_angle description — still open: "tasaisesti nouseva käyrä" suggests a straight line, but the curve is a sine that levels off — "nouseva ja loiveneva käyrä".
- solutions.md:161 (fy7-4-L3-01) — still open: "langan jännitys" is twice the weight only for both threads together — "lankojen yhteinen jännitysvoima".

## Checked
- Hash dd862f8c34869c9e (--lang fi-easy) at the start and the end.
- The packet's diff shows the changed Kaava rows run together ("F = I l B F = …"). In solutions.md they are correct `aligned` blocks with one equation per row, so this is not a finding.
- All eleven changed Kaava derivations (L1-07, L1-08, L2-02, L2-04, L2-05, L2-06, L2-07, L3-01, L3-03, L3-04, L3-05: basic law first, unknown solved in symbols) are algebraically right and lead to the substitution that follows.
- Recomputed with my own formulas for the changed solutions: 0,30 N; 0,0940 N; 0,0736 T; 18 m/s²; 0,0851 T (half range 0,0018 T); 0,0405 T; 5,27 m; 2,354 A; 1813 A; 0,351 T and μ = 0,200; 54,25 A. All agree with solutions.md and exercises.json.
- L3-03 new text: the horizontal force over the weight is tan 74° = 3,49, so "noin 3,5 kertaa" is right. The vertical component does give a horizontal force on an E–W wire, and the support condition is right.
- L3-04: friction μN with N = mg (vertical field, horizontal force) and the signs of ΣF and b are right.
- L3-05 and L2-08: only split into paragraphs, physics unchanged.
- The four pick figures: I down, B left to right; the dot (towards the viewer) is the correct option, and the other three show the named errors.
