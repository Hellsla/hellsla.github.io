VERDICT: PASS
CONTENT-HASH: 30bacae5ca0409f4

## Blocking

## Polish
- lesson.md:74 — “In a liquid at depth $h$” does not repeat the condition the theory gives; “In a liquid at rest with constant density, …” would put it next to the formula.
- lessons/FY3/fy3-4/sim.js:233 — the English simulation prints decimal commas (“98,1 kPa”, “h = 10,0 m”) while the English text writes 98.1; use the language's decimal sign as fy3-1's `DEC` does.

## Checked
- Read in full: the English lesson.md, inquiry.json, exit ticket and the simulation's strings (lang/en.json, fy3-4). The simulation's code is identical to the Finnish packet's.
- Recomputed in one script from the task data: 300 kPa; dam 294 kPa; example 218.72 kPa and 1765.8 N; weight 29 430 N (305.8 N mistake); predictions 150.05 to 199.1 kPa (1.33 times) and 199.1 to 222.6 kPa (11.8 %); barometer 0.757 m (10.3 m mistake); density 891.9 kg/m³ (2179 and 0.892 mistakes); eardrum 29.4 kPa, 1.77 N; ticket 49.05 and 150.05 kPa. All agree.
- Every choice task has exactly one correct option; each distractor is wrong and its feedback names the actual error.
- exp-1 locks ρ, exp-2 locks h; both start states are reachable on the sliders. The slope 9.80 kPa/m from the rounded readings is inside the tolerance.
- sim.js code read; its physics run in the Finnish preview only (7 slider settings, `simState` as calculated); for English the captures of the simulation and exp-1 were opened, exp-2's not.
- Figures opened as 390 px captures: bricks, water column, (h, p) graph (its end points match 101 and 199.1 kPa). Hero, diver photo and closing scene judged from their descriptions only.
- Conditions: liquid at rest, constant density and incompressibility are stated in the theory, the example or the simulation's assumptions; p₀ on both sides of the dam and the window is explained.
- Terms ρgh, gauge pressure and total pressure are used the same way in the theory, feedback, summary and ticket. No later-course physics.
- Hash the same at the start and the end.
