VERDICT: PASS
CONTENT-HASH: d3dbe4e61306d054

## Blocking
None.

## Polish
- (C, optional) k7 a) principle: "In every transformation of this chain part of the energy becomes heat." In the drag, tyre and transmission step all of the kinetic energy concerned becomes heat, not only a part. The model answer says this correctly, so no wrong picture is left.
- Carried from earlier reports (C): k6 d) criteria 2 (timing) and 6 (wind is not steady) lie close to each other.

## Checked
- Changed text: git diff against origin/main shows one changed sentence, the principle of k7 a) in solutions.md. The version on origin/main has hash 9f3abd85fe78d62e, the one the previous science PASS covers.
- The old sentence claimed heat loss in every energy transformation in general, which is too strong. The new one limits the claim to the cycling chain, where it holds: muscles (about three quarters to heat), transmission, tyres and air, and real riding uphill and downhill. It agrees with the model answer, the k7 a) criteria, k7 b) (efficiency 25 %) and conservation of the total energy. The same claim appears nowhere else in the exam. No later-course physics was added.
- Recomputed with an own script from the task data: all 23 numerical answers of k2-k7 agree within 1 %. Rubric points sum to each part's points. The key of k1 is the same in the three languages.
- Numbers in solutions.md compared with fi section by section: identical. The unchanged prose of this language was not reread in full; it rests on the previous PASS.
- practice.py check FY2/koe: OK. Hash the same at the start and the end.
