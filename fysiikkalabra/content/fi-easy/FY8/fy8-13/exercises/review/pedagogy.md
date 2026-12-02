VERDICT: PASS
CONTENT-HASH: c6a48e393b5fb533

## Blocking

## Polish

- exercises.json L2-02 — the text does not say "at most", so a student who rounds 4.1667 h to 4.2 h is marked wrong by the 2 % tolerance (4.2 > 4.182). Fix: say "enintään" in the question, or add feedback for 4.2 that points to the rounding rule in the solution.
- exercises.json L3-05 — tolerance 0.04 rejects 2.4 h (limit 2.392) for the same reason. The task already says "enintään" and part d) asks how to choose the time, so this is fine; a rounding hint is optional.

## Checked

- L2-02, L3-05 rounded down: 4.1 h gives 98.4 µSv, 4.2 h gives 100.8 µSv; 2.3 h gives 24.4 µSv, 2.4 h gives 25.5 µSv. The reasoning is correct and the solution explains it.
- L3-04 d rounded down: 58.75 gives 58, and the maximum-concentration reasoning is valid (59 would exceed the target). The tolerance still accepts 58.75 and 59.
- The solution shows the check H = Ḣt ≤ limit, which teaches that a limit is a maximum.
- L1-06 "keskimääräistä pitkän aikavälin" wording matches the glossary entry for effective dose and does not give the answer away.
- answers.py matches exercises.json and solutions.md.
- The rest is unchanged from the earlier PASS.
- Hash checked at start and end.
