VERDICT: PASS
CONTENT-HASH: 37c0d2a9eb9abc3a

## Blocking

## Polish
- solutions.md L3-03, exercises.json L2-07 — The load's own volume, and so its buoyancy, is still ignored. This suits the level. One clause ("kuorman tilavuutta ei oteta huomioon") would state the model. Carried over from the previous round.

## Checked
- exercises.json L3-05: the task now says "Nesteen vastus ja ympäröivän veden liike jätetään huomiotta". This states the condition that the added-mass (B-type) polish item asked for. With it, a = g(ρ_vesi/ρ − 1) is the right model.
- solutions.md L3-05 Periaate: it now states the same condition, word for word as in the task. The two agree.
- Recomputed L3-05: 9,81 · (1000/600 − 1) = 6,54 m/s². This agrees with answers.py line 28, which did not change.
- solutions.md L2-03: the change from = to ≈ is right, because 5,00·10⁶/1020 = 4901,96… is rounded. The answer 4,90·10³ m³ and answers.py line 19 still agree.
- No other line changed. The rest of the previous PASS holds.
- Content hash was 37c0d2a9eb9abc3a at the start and at the end.
