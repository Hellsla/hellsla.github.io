VERDICT: PASS
CONTENT-HASH: 72cc4d2860b10227
SCOPE: delta added-exercise from ea176040c16f5b9c base 9c37f44451b9

## Blocking
None.

## Polish
None.

## Checked
- L1-09: the flux changes through both rings, but only the closed one carries a current round the ring; the work done becomes the ring's internal energy. Distractors wrong, feedback right.
- L1-10: only the aluminium disc moving between magnets uses eddy currents. The new solution wording places the changing flux in the parts of the disc that pass the magnets, which is right.
- L2-10: recomputed as a dipole falling through a resistive ring: the force is never downwards, the mechanical energy lost equals the heat in the ring, and the speed below is smaller than in free fall (2.41 against 2.43 m/s with my example values).
- L2-10, new feedback: extra speed and the ring's current would need energy from nothing; right, and it agrees with the solution.
- two-rings-task and falling-magnet-task rendered from their code: velocity arrows and symbols are now blue (VEL), directions agree with the texts, no answer shown. My earlier polish item is done.
- answers.py run: every numeric answer in exercises.json is within its tolerance, and every multiple-choice task has one correct option equal to `answer`. The unchanged tasks were not re-derived in this delta.
