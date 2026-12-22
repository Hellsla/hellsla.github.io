VERDICT: PASS
CONTENT-HASH: f78b3e5aa077a8ee

## Blocking

## Polish

## Checked
- Full packet read (lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, model.js, sim.js, guardrails); `git diff origin/main -- assets/sims/fy4/fy4-9/sim.js`: only scene, cart, wheels, bumper, `vec()` arrow heads, graph card, curve glow and present-moment marker changed; model calls, `simState` keys, scale, arrow lengths (34 px per m/s, 22 px per kg·m/s, 1 px per N, signed) and readout unchanged.
- New arrow head: the tip still lies at x0 + L, the head shrinks for short vectors (≤ 0,7 L), the direction follows the sign of v_x, p_x and F_x; the red force arrow is drawn only while F_x < 0 (bumper pushes left). Wheel rotation angle = distance / radius, clockwise for motion to the right (rolling without slipping). Present-moment marker sits on the last recorded (t, F_x) point. Mass option labels show the same values 0,50 / 1,0 / 2,0 kg.
- Recomputed in one script (node on model.js vs. my own formulas Δt = (π/2)√(m/k) or π√(m/k), F_max = v₀√(km), I = −m v₀ or −2m v₀) for all 18 mass × bumper × type runs: all agree; exp-1 0,0393/0,0785/0,157 s, 80,0/40,0/20,0 N, −2,00 N·s; exp-2 −2,00 and −4,00 N·s, v = −2,00 m/s; exp-3 −1,00/−2,00/−4,00 N·s.
- Half-sine pulse: impulse 2F_maxΔt/π = m v₀, mean force 0,64 F_max as the model box says; largest crush 0,222 m and spring compression 0,283 m stay inside the 0,32 m bumper; longest contact 0,444 s and largest force 113 N fit the graph.
- Text numbers: retrieval 6,0 m/s (360, 20 distractors), worked example 870 N (3,48 kg·m/s, 145 N sign error, ratio ≈ 1500), Etsi virhe −4,0, siirto 80 N (4,0; 0,20; 800; 400 N; ≈ 8 kg), check-2 12 m/s (24; 5,4; 12 000; 43 km/h; 450 N), check-1 ±120 kg·m/s, liikemäärä figure 9,0/9,0/−4,5, Kaava example 2,0 N·s and 1,0 m/s: all correct.
- pysaytys figure read against its axes: kova peak −80 N at 0,020 s, ends 0,039 s; pehmeä −20 N, ends 0,157 s; equal shaded areas; matches the model.
- Experiments isolate the varied parameter (locked m, v₁, type / bumper / mass); simState gives dt, Fmax, I, v2, dp, p1.
- Every prediction and check has exactly one correct option; distractor feedback correct; johtopäätös and check-3 model answers state I = Δp, longer time, smaller mean force, weight term handled.
- Definitions, signed area, F_ka condition, impulse principle derivation (constant force, then variable force) consistent with glossary and summary; scope inside FY4 central contents.
- Sim screenshot at 1280 px: arrows, bumper, wall and graph read correctly.
