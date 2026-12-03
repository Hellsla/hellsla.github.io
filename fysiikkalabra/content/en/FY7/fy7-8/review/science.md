VERDICT: PASS
CONTENT-HASH: 8658315659e9a1d8

## Blocking
None.

## Polish
- content/en/FY7/fy7-8/lesson.md:163 — "about 1.73 times the power of the two-wire model" is correct under the stated condition (same U, I and cos φ), but it compares three conductors with two. A reader could take it as "three-phase is more efficient per conductor". Optional fix: add "with three conductors instead of two" (C-level, not an error).

## Checked
- lesson.md:159–163: $P = \sqrt{3}\,UI\cos\varphi$ is the right active-power formula for a balanced three-phase load. $U$ is the line (phase-to-phase) voltage and $I$ the phase-conductor current, both named correctly with units. "Power factor one when current and voltage are in phase" is correct. The condition "evenly loaded" is stated.
- Recomputed: √3 ≈ 1.732, so the "about 1.73" is right. 400 kV, 800 A, cos φ = 1 gives 554 MW three-phase against 320 MW in the two-wire model.
- Scope: the formula sits in a ### subsection under the Formula section. It is described as the real grid's power, while the chapter's calculations keep the two-wire model $P = UI$ "unless the task says otherwise". It stays within the FY7 content on transmission and conflicts with no scope note.
- lesson.md:220: the summary bullet matches the theory subsection word for word in its physics (line voltage, √3, cos φ).
- Consistency: the grid figure caption (line 46) and the transmission text (line 61) agree with the three-phase statement. The exercise text (exercises.json:39) uses the same terms "line voltage" and "power factor". The polish item in my previous report (the lesson did not give the formula that the exercises use) is now resolved.
- The rest of the lesson, inquiry.json and the numbers I checked before are unchanged by this diff. The two-wire loss values (12 %, 3.0 %, 0.75 %; transfer 300 A, 720 kW) still hold.
- The hash (--lang en) is the same at the start and at the end.
