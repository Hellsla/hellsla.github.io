VERDICT: FAIL
CONTENT-HASH: fa10c33a8f72943a

## Blocking
- **A** `exercises/exercises.json:410` (L3-01, answer 85 dB) — the page accepts at least ±2 %, that is 83.3–86.7 dB. The set's own named misconception, adding 3 dB for two unequal sources, gives 82.8 + 3 = 85.8 dB, which is marked correct. The task's own tolerance 0.01 does not narrow the window. — Ask how many decibels the total level is above the announcement's level alone: own value 4.63, answer 4.6 dB, tolerance 0.02. The wrong ways then give 5.8 dB (crowd + 3 dB), 3.0 dB (announcement + 3 dB) and 2.8 dB (crowd alone), all rejected. Update `exercises/solutions.md:110` and `answers.py` to match.

## Polish
- `exercises/exercises.json:193` (L2-05) — the window 5.91–6.15 dB also accepts the first doubling alone (6.1 dB) and the model value 6.02 dB, so the check does not show that the mean was computed. The solution shows it.
- `exercises/exercises.json:437` (L3-04) — ±5 % (304–336 m) also accepts the power from one reading at 5, 10 or 20 m (319, 309, 328 m) instead of the mean of four. Part c asks for the reason, so the solution covers it.

## Checked
- Read: the exercise packet; exercises, solutions and answers.py in full, the brief, bank plan and figure code with very long lines cut. The task-card captures were not opened.
- Every numeric answer recomputed by script from the task data with own formulas; all agree with the keys within the data's figures.
- No listed mistake value lies inside its task's window.
- Independent sources: intensities are added, never levels; the condition is stated in the tasks.
- Point-source tasks state even spreading and no reflection or damping.
- L3-02: 30 dB at 0.50 m gives 16 m, with the ideal conditions stated.
- L3-03: a negative level means an intensity below I₀, 3.2·10⁻¹³ W/m², not a negative one; the threshold is tied to about 1000 Hz.
- L3-05: speaker and drum intensities are added before the distance is solved, 45 m.
