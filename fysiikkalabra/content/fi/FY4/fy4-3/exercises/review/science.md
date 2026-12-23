VERDICT: FAIL
CONTENT-HASH: 0114b3e13c1db6ce

## Blocking
- solutions.md:222 (L1-07) — A: "Pöydän paino lattiaan kuuluu …" puts a weight in the table–floor interaction. The lesson defines weight as the Earth's gravitational force, and this task's feedback says it acts on the table — write "Pöydän voima lattiaan kuuluu pöydän ja lattian vuorovaikutukseen. Pöydän paino on Maan voima pöytään."

## Polish
- solutions.md:227 (L1-08) — "eli lasta vastaan" is unclear: the rope pulls the child towards the sled — drop the words.
- solutions.md:239 (L2-05; L1-02 likewise) — the text says a long rectangle, but the drawn body is the ordinary 120 × 70 box — draw it longer or drop the word.
- solutions.md:61 (L1-04) — the road's force F is drawn from the middle of the front side; in L3-04 the road's force is at the road surface — draw it at the surface.
- exercises.json (L1-03, first-law reason) — (carried over) the feedback does not say that the skater starts to move — add it.

## Checked
- Mode: delta. The two new diagrams judged in context; the Finnish solutions.md was not re-read in full. The blocking sentence is outside the diff and was missed earlier; it was found in the full en and fi-easy reviews.
- All 19 numeric answers recomputed with my own formulas: each is within tolerance and agrees with answers.py.
- Task numbers, data tables, tolerances and answers compared by script across fi, en and fi-easy: no difference. All 14 diagram specs are identical.
- L2-05 diagram (preview render): only the two pulls on the rope, equal and opposite, starting at its ends. Leaving out G agrees with "weight ignored". Labels F_A and F_S match the text and the equation.
- L3-05 diagram: G from the centre, N from the contact surface beside it, the rope's force forwards, friction backwards from the rear bottom corner. 3.4 N each way and 8 N each way, one scale, sum zero. The text says the G and N lengths are chosen. Labels F_ka and F_k match.
- No third-law pair stands in one diagram; no velocity or acceleration is drawn as a force.
- The other 12 spec diagrams, karry-hevonen and anturit viewed as rendered in the preview; labels match the solutions as far as the delta needs.
- Hash the same at the start and the end.
