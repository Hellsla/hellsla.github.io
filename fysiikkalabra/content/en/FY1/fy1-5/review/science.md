VERDICT: PASS
CONTENT-HASH: 60ea437d121ed4a8

## Blocking

## Polish
- lesson.md:52 — "In the examples of this chapter the object moves in the positive direction" does not hold for the stop-and-think at lesson.md:42, where the walker moves with v = −2.0 m/s — write "In most examples of this chapter" or name the exception.
- lesson.md:55 and 184 — "the slope is the speed" holds as such only when v > 0; the theory at line 39 gives the speed as |v| — add "when v > 0" in the summary, as its second bullet already does.
- inquiry.json `aineisto` (feedback of the correct option) — the slope is taken from the raw points at 1.0 s and 5.0 s, although the task asks for the fitted line — read two points on the line, e.g. (0 s; 0.44 m) and (5.0 s; 2.9 m), which gives 0.49 m/s ≈ 0.5 m/s.

## Checked
- All lesson, inquiry and exit-ticket numbers recomputed in one script with own formulas: all agree.
- Worked example: 2922 days, 0.0088602 AU/day, 144.89 AU, 2.17·10^10 km; 15 February 2026 gives 142.56 AU, 0.49 AU below the JPL value.
- Solar deceleration integrated from 119 AU over 8 years (radial): 0.087 km/s and 0.078 AU, as the text states.
- Voyager source values were compared with the course scope notes only, not looked up; the 119.0 AU (Burlaga) differs from the notes' 119.7 AU (NASA/JPL) and is cited.
- Example data: least squares 0.49 m/s and 0.44 m; the s : t ratios decrease as stated.
- Simulation run in the built English page at eight settings, including both experiments' 2, 4 and 8 s and the extreme 10 m, 5 m/s, 10 s: s, Δs and the slope are right and stay in range.
- Experiments 1 and 2 lock s0 and v, vary only t, and simState gives the measured keys.
- Choices: exactly one correct option each, distractors wrong, feedback physics right; numeric mistakes 1092, 270, 7 and 3 reproduce.
- Graph figure coordinates are to scale (3 m/s, s0 = 5 m, triangle 2 s and 6 m); motion diagram gaps equal; the four option figures match their texts.
- Scope: only s = s0 + vt; no later-course physics needed.
