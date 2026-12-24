VERDICT: PASS
CONTENT-HASH: f3ab7f8b87900d9c

## Blocking
- None. The L1-07 finding of the FAIL report on 0114b3e13c1db6ce is fixed.

## Polish
- solutions.md:227 (L1-08) — "eli lasta vastaan" is unclear: the rope pulls the child towards the sled — drop the words.
- solutions.md:239 (L2-05; L1-02 likewise) — the text says a long rectangle, but the drawn body is the ordinary 120 × 70 box — draw it longer or drop the word.
- solutions.md:61 (L1-04) — the road's force F is drawn from the middle of the front side; in L3-04 the road's force is at the road surface — draw it at the surface.
- exercises.json (L1-03, first-law reason) — the feedback does not say that the skater starts to move — add it.
- solutions.md:105 (L2-01, new wording) — "sen painon" can be read as the table's weight — write "ylemmän kirjan painon".
- The first four items are carried over from the FAIL report.

## Checked
- Mode: delta. Only the change since the FAIL on 0114b3e13c1db6ce was read; the rest of the set was not re-read. By script, commit 940521c5ca has the FAIL hash, and since then only three places in solutions.md and one option with its feedback in exercises.json changed.
- L1-07 solution: the force on the floor is now called the force of the table, and the weight of the table is the force of the Earth on the table. Right.
- L1-07 third option (force of the table on the floor): still wrong, since it is another interaction. Its feedback says so and agrees with the solution. Exactly one option is correct.
- L2-01 and L3-02, reasonableness: a force equal to the weight now acts on the table. True because everything is at rest, as both tasks say. It agrees with the sums 13.0 N and 0.60 N.
- Every sentence with "paino" listed by script: no other force on a surface is called a weight.
- From the earlier reading, not repeated now: all 19 numeric answers recomputed, the numbers and diagram specs compared across the three languages, and the force diagrams viewed in the preview. The change touches no number, tolerance or diagram. That reading was itself a delta: it judged the two new diagrams (L2-05, L3-05) and did not re-read the Finnish solutions.md in full. The full readings that day were of en and fi-easy.
- Hash the same at the start and the end.
