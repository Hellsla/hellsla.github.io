VERDICT: PASS
CONTENT-HASH: ba8f7eb650ab0b44

## Blocking

## Polish
- lessons/FY4/fy4-6/figures.py:335 (`kalteva-ydin`, 40°) — the Ydinajatus diagram shows the box at rest on a wooden plank at 40°, which needs μ₀ ≥ tan 40° ≈ 0,84, more than any of the lesson's own wood values (μ₀ = 0,50 puu puulla). Minor. Fix: draw it at about 25° like the Kaava figure's range, or leave it unnumbered as now (no number is stated, so this is not an error).
- content/fi/FY4/fy4-6/lesson.md:185 — "Siksi raskas kaappi on vaikeinta saada liikkeelle" ties the effect to "raskas". The reason is μ₀N > μN, which holds for any mass. Minor. Fix: "Siksi kaappi on vaikeinta saada liikkeelle".
- inquiry.json `johtopaatos` model — "noin kulmalla 27°": the model's limit is 26,6°, and 27° is the first whole degree at which the box slides. Minor. Fix: "rajakulman 26,6° jälkeen, simulaatiossa kulmalla 27°".

## Checked
- I recomputed every number in one script from the task data with my own formulas, and they all match lesson-answers.py and the text: Moon 97 N; worked example F_μ = 48,0 N, a = 1,48 m/s², G_x = 75 N, 4,1 m/s² without friction; sim 3,4 / 6,7 / 8,6 N, the slip at 26,6°, sliding friction 5,2 N, N₂₆ = 17,6 N; exp-1 μ₀ = 0,499 (both 26° and 27° fall within ±2,2 %); the mistake values sin and cos; a₃₅ = 3,22 m/s²; the spring-scale mean 0,350 and the mistake value 3,44; siirto 20,3 N with mistakes 75,8 and 78,5; check-2 0,306; check-3 N 184 N, F_μ 46 N, T 113 N; the `voimakuvio` fence values.
- Friction graph to scale: 50 N at F = 50 N and a drop to 35 N, with N = 100 N.
- Terms follow the guardrails: lepokitka ≤ μ₀N, täysin kehittynyt lepokitka eli lähtökitka, liukukitka. No "liikekitka".
- N = mg cos α carries its condition everywhere: theory, kalteva, summary, misconception, glossary. The empirical model's limits are stated (dry surfaces, independent of area and speed). The mass-independent slip angle is given as "tämän mallin mukaan".
- Example J (truck bed, walking) gives the right mechanism: friction opposes relative sliding.
- Worked example: interactions, axes and signs follow the diagram, solved symbolically first, two significant figures justified.
- sim.js implements the stated model (static if G_x ≤ μ₀N, otherwise μN and a = g(sin α − μ cos α)). Velocity is blue and off the force diagram, and every force comes from its correct point. simState gives Gx, N, Fmu and a. exp-1 locks surface and mass and exp-2 locks surface and angle, so each isolates its varied parameter.
- Option figures: valitse b/c/d each carry one error (friction direction, missing friction, weight direction). The virhe figure's only error is a vertical N. The malli-veto forces and directions are right, with friction down the slope while the box moves up.
- Every choice item has exactly one correct option, and the feedback physics is correct (kertaus, pred-1, pred-2, virhe, valitse, check-1).
- The exit ticket and the explain models agree with the theory.

## Scores
- 1 Physics and mathematical correctness: 5. Every number is reproduced, conditions are stated, and the models are correct. Findings above: three Minor, none A or B.
- 6 Experimental reasoning (physics): 5. The rajakulma and spring-scale methods are correctly modelled, the rounding is justified by the angle resolution, the origin fit is physically motivated, and model values are labelled as such.
