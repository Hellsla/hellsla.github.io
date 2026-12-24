VERDICT: PASS
CONTENT-HASH: 52f2a7c9dbf2014d

## Blocking
None.

## Polish
- `exercises/solutions.md:233` (L3-05) — the rounding reason gives the mountain's width two significant figures, but 600 m has three under the house rule; name the datum that really has two, or give three figures.
- `answers.py` (L2-05) — the comment speaks of reaction time, while the task's systematic error is a playback delay.

## Checked
- Read: the exercise packet (exercises, solutions, answers.py, brief, judge list; course section and guardrails identical to fy5-15's by diff). The slit-grid picture was opened; the task-card captures were not. Lesson files not opened.
- Every numeric answer recomputed by script from the task data; own values and keys agree: 35, 70, 3.0, 240, 48, 0.75, 5.0, 190, 380, 343, 8.0, 32, 32, 3.0, 22, 4.5, 35, 200.
- Obvious wrong answers lie outside the windows: L3-02 arctan 20.6°, L2-05 a single reading 255 or 316 m/s, L3-04 without halving 54.6°.
- No listed mistake value lies inside its task's window.
- Reflection angles are measured from the normal; refraction uses sin α₁/sin α₂ = v₁/v₂ with constant frequency.
- Diffraction is judged by comparing the wavelength with the opening or obstacle, not as a sharp limit.
- Slit grid: wavelength 4 squares, slit 6 squares, as the task and solution read it.
- L2-05: the slope of the line removes the constant delay; 120 m in 0.35 s gives 343 m/s.
- Tasks answered in words: the model answers name the mechanism and agree with the brief.
