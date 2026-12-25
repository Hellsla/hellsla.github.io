VERDICT: PASS
CONTENT-HASH: f88d6f3197eff37b

## Blocking
None.

## Polish
- content/en/FY5/fy5-15/lesson.md:12 — "loudness" stands both for the quantity described by I and L and, later, for what the ear perceives (tarkistus-3 separates the two) — where I or L is meant, "strength of a sound" would keep them apart.
- content/en/FY5/fy5-15/inquiry.json:347 — a busy street is 70 dB here but 80 dB in the scale figure; both are plausible orders of magnitude, and the Finnish has the same pair — use one value in all three languages if the text is opened again.
- content/en/FY5/fy5-15/inquiry.json:289 — a banquet hall without reflections is stated but unlike a real hall (same in Finnish) — an outdoor scene would fit the model better.

## Checked
- Compared with the Finnish lesson: every number in inquiry.json and exit-ticket.json is the same, field by field; lesson.md read side by side, same values, conditions and exceptions.
- Own script: experiments 96.0/90.0/84.0/77.9 dB and 90.0/93.0/96.0/100.0 dB; 3.98, 0.995, 0.249, 0.062 mW/m².
- Own script: worked example 3.98·10⁻³ W/m² and 5.00 W; 83.0 and 70.4 dB; siirto 0.969 dB (mistakes 3.0, 1.76); virhe 3.16·10⁻⁶ W/m² (wrong value 8.1 dB); check 2 100; exit 84.8 dB.
- Free-field condition kept in the caption, theory, summary, worked example and exit ticket; dB(A) and sound pressure level kept apart from intensity level.
- Trillion = 10¹², billion = 10⁹ and "a trillionth" match the Finnish biljoona, miljardi and biljoonasosa.
- Figures: graph points sit at 90.0/84.0/78.0/71.9 dB in pixel coordinates; the cone picture has 1, 4 and 9 cells; bars to scale.
- Simulation read as code: I = NP/(4πr²), L = 10 lg(I/I₀). The latest change adds a pause that stops only the arcs; readings are still computed. The latest test change adds one assertion and removes none.
- English simulation strings: quantities, units and P_tot agree with the calc box.
- One right option per choice; distractors and feedback right; each experiment varies one parameter.
- Not done: the simulation was not run in a browser, and no English screenshots existed.
