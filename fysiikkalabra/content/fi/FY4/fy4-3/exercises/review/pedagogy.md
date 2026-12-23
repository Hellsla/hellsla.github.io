VERDICT: FAIL
CONTENT-HASH: 9a64007889814346

## Blocking
- exercises/solutions.md:277 (fy4-3-L3-05) — the solution writes ΣF = F_ka − F_k = 0 with no force diagram, chosen body or positive direction, unlike the set's other force balances. — Add a "Voimakuvio" step before "Kaava" for the cart (G, N, rope force, friction; a = 0; positive direction).
- exercises/solutions.md:234 (fy4-3-L2-05) — same: ΣF = F_S − F_A = 0 with no diagram. — Add the rope's force diagram (F_A, F_S, positive direction) before the equation.

## Polish
- exercises/exercises.json:386 (L3-05 b) — "Nopeuden ollessa vakio kärryn liikettä vastustavat voimat ovat yhtä suuria kuin köyden voima" hands the student the first-law step of a) and b). — Delete the sentence.
- exercises/exercises.json:210 (L2-06 a) — air resistance is the only horizontal force, yet the solution says the net force is zero. — Write "likimain nolla, koska ilmanvastus on niin pieni, ettei nopeus muutu havaittavasti".
- exercises/solutions.md:200 (L3-03) — garbled sentence. — "Kolmannen lain mukaan alempi vaaka vetää ylempää alas yhtä suurella voimalla, ja juuri tämän voiman ylempi vaaka näyttää."
- exercises/solutions.md:224 (L1-08) — "osoittaa lapsesta kelkkaa kohti eli lasta vastaan" confuses, and there is no diagram. — Drop "eli lasta vastaan"; add the child's force diagram.
- exercises/exercises.json L1-02, L1-08, L2-09, L3-01 — the first two only repeat the given number with no reason step, and the last two are a level easier than labelled. — Add "reason_prompt" to L1-02 and L1-08; consider a second step in L3-01.

## Checked
- Full review (packet mode: full); captures of exercise figures, tables and solutions.
- Counts 9/9/5 meet 5/4/3 and 20; no task repeats the airliner example.
- Goals covered: force needs no motion, third-law pairs on different bodies, curling-type "no forward force".
- Choice feedback names each misconception.
- fy4-3/anturit is legible, gives the needed values, and its description gives the same data.
- L2-05 and L3-05 tables render with decimal commas and no clipping.
