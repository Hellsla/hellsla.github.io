VERDICT: FAIL
CONTENT-HASH: 42562ddaf06692ab

## Blocking
- solutions.md:244 (L1-07) — A: "The weight of the table on the floor belongs …" puts a weight in the table–floor interaction. The lesson defines weight as the Earth's gravitational force, and this task's feedback says it acts on the table — write "The force of the table on the floor belongs to the interaction between the table and the floor. The weight of the table is the force of the Earth on the table."

## Polish
- solutions.md:251 (L1-08) — "against the child" is unclear: the rope pulls the child towards the sled — drop the words.
- solutions.md:265 (L2-05; L1-02 likewise) — the text says a long rectangle, but the drawn body is the ordinary 120 × 70 box — draw it longer or drop the word.
- solutions.md:65 (L1-04) — the road's force F is drawn from the middle of the front side; in L3-04 the road's force is at the road surface — draw it at the surface.
- exercises.json (L1-03, first-law reason) — (carried over) the feedback does not say that the skater starts to move — add it.

## Checked
- Mode: full. exercises.json, solutions.md and answers.py read in full. The packet's lesson brief was empty, so notation was compared with the English lesson.md, read for the lesson review.
- All 19 numeric answers recomputed with my own formulas: each is within tolerance and agrees with answers.py.
- Task numbers, data tables, tolerances and answers compared by script across fi, en and fi-easy: no difference. All 14 diagram specs are identical.
- L2-05 diagram (preview render): only the two pulls on the rope, equal and opposite, starting at its ends. Leaving out G agrees with "weight ignored". Labels F_A and F_W match the text and the equation.
- L3-05 diagram: G from the centre, N from the contact surface beside it, the rope's force forwards, friction backwards from the rear bottom corner. 3.4 N each way and 8 N each way, one scale, sum zero. The text says the G and N lengths are chosen. Labels F_av and F_f match.
- No third-law pair stands in one diagram; no velocity or acceleration is drawn as a force.
- The other 12 spec diagrams, karry-hevonen and anturit viewed as rendered in the preview; labels match the solutions.
- Hash the same at the start and the end.
