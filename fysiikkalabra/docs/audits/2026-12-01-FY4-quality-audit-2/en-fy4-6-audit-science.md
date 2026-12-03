VERDICT: PASS
CONTENT-HASH: bfff422659ff41cb

## Blocking

## Polish
- lesson.md:123 — "static friction acts on it, equal to the pull" holds for a horizontal pull; the graph (line 125) says "horizontal force" but the paragraph does not — add "horizontally" after "pulled" (C, Minor).
- inquiry.json `aineisto` — the theory (lesson.md:277) says μ is the slope of the line through the origin of the (N, F_μ) graph; the task asks for the mean of the ratios. Both are fine; one clause in the solution's Reasonableness ("the mean of the ratios is close to the slope of the fitted line") would link them (Minor).
- inquiry.json `check-2` solution — "two significant figures like the angle 17°": the reason is fine, but an angle's precision limits tan α less directly than a length's; "the angle is known to a degree: tan 16.5°–tan 17.5° = 0.30–0.32" would justify it as exp-1 does (Minor).
- sim.js:1108 — the arrow scale is S0·4/m, so in exp-2 the force diagram looks identical for 2, 3 and 4 kg. The canvas note says the scale depends on the mass, so it does not mislead; just noting it for the experiment's wording (Minor).

## Checked
- One script recomputed every number from the task data (friction graph 50/35 N, worked example F_μ = 48.0 N and a = 1.48 m/s², sim values 3.41/6.71/8.60 N, 26.57°, 5.24 N, 3.22 m/s², the exp-1 answer tan 26.5° = 0.499 with tan 26°/27° inside the 3 % tolerance, the spring-balance mean 0.350 and the 3.44 mistake, siirto 20.3 N and its mistakes, check-2 0.306, check-3 T = 113 N, Moon 97 N). All agree with lesson-answers.py and the texts.
- Worked example: solved symbolically first; arrow lengths in the SVG match G, mg cos α, μN, mg sin α (scale 0.95 px/N); the axes and signs agree with the diagram.
- Static vs sliding friction, μ < μ₀, F_μ0 ≤ μ₀N, and the name "maximum (fully developed) static friction" follow the guardrail. N = mg cos α carries its condition everywhere (theory, misconception, summary, glossary).
- Friction in the direction of motion (pickup truck with drag ignored, walking, moving walkway) is causally right: it opposes relative sliding.
- sim.js implements the stated model (rest iff G_x ≤ μ₀N, else μN and a = g(sin α − μ cos α)). simState gives Gx, N, Fmu, a; exp-1 locks surface and mass and varies α; exp-2 locks surface and α and varies m.
- Predictions: exactly one correct option each; every distractor's feedback is correct. The conclusion's model answer correctly says the mass-independence of the limiting angle was not measured.
- Force figures (figures.py): virhe has exactly one error (N vertical); valitse b/c/d each have one error matching their feedback; malli-veto shows four forces, dashed components and v off the body; the check-3 rubric asks only what the task gives.
- Scope: weight and friction, determining μ experimentally, buoyancy and drag only named (slot clarification). All inside FY4.

## Scores
- Dimension 1 (physics accuracy): 5. No errors; conditions are stated where they are used.
- Dimension 6 (internal consistency, physics): 5. Theory, summary, sim boxes, feedback, model answers and exit ticket agree.
- Findings: all Minor; none is A or B.
