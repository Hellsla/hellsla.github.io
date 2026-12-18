VERDICT: PASS
CONTENT-HASH: 7004eed89901aa34

## Blocking

## Polish
- assets/sims/fy4/fy4-9/sim.js:1136, 1141, 1143 — the mass, collision and speed option labels and the button texts are literals in sim.js, not `lang/fi.json` strings — move them to `sims.fy4-9` when the sim is next touched.

## Checked
- Full packet read: lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, model.js, sim.js; `git diff origin/main -- sim.js` (drawing only).
- Drawing change keeps the physics: arrows still drawn from signed v_x, p_x, F_x with the same scales (34 px per m/s, 22 px per kg·m/s, 1 px per N), the new head's tip sits at the signed length; bumper compression still X(XB + c); wheel angle = distance/radius (rolling without slipping, correct sense after a bounce); the marker is the last recorded (t, F_x) point; simState and its keys (dt, Fmax, I, v2, dp, p1) unchanged.
- One script ran model.js in node and my own formulas (T = π/2·√(m/k), F_max = v₀√(km), half-sine impulse 2F_maxT/π = mv₀, bounce 2T and −2mv₀): exp-1 0,0393/0,0785/0,157 s, 80,0/40,0/20,0 N, −2,00 N·s; exp-2 −2,00 and −4,00 N·s, v = −2,00 m/s, Δp = I; exp-3 −1/−2/−4 N·s, 28,3/40,0/56,6 N — all match the feedback, model answer and lesson-answers.py.
- Model box: mean 0,64 F_max (2/π) right; largest crush 0,222 m (spring 0,283 m) < 0,32 m bumper; longest contact 0,444 s inside the 0,5 s axis.
- Lesson and inquiry numbers recomputed: figure momenta 9,0/9,0/−4,5; 2,0 N·s and 1,0 m/s; worked example 3,48 kg·m/s, 870 N, ratio ≈ 1500, sign-error 145 N; retrieval 6,0 m/s (distractors 20, 360); Etsi virhe −4,0; siirto 80 N (mistakes 4,0/0,20/800, 400 N, ≈ 8 kg); check-2 12 m/s, 43 km/h, 450 N (mistakes 24, 5,4, 12 000).
- pysaytys figure to scale (half-sine peaks −80 N at 0,0197 s and −20 N at 0,0785 s, ends 0,0393 and 0,157 s); check-2 triangle 900 N, 6 and 12 ms (shot); kimpoaminen figure Δp = p − p₀ head to tail, I parallel (shot); sim at 1280 px (shot).
- Each experiment locks the other three parameters and varies one; exactly one correct option in every choice, every distractor's feedback right.
- Causality and derivation (ΣF = ma, constant force; signed area for a varying force; support force = net + weight) right.
- Exit ticket, check-3 criteria and model answer agree with the theory; scope inside FY4 (liikemäärä, impulssi).
- Hash 7004eed89901aa34 at start and end (`--lang fi-easy`).
