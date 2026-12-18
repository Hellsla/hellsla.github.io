VERDICT: PASS
CONTENT-HASH: 60d4488eb57e5c83

## Blocking

## Polish
- inquiry.json check-3 model — the hook has the cyclist stop at the shop to buy milk, but the model answer gives the graph only a rising part and a falling part. Add "and a horizontal part while he is at the shop", so the answer matches the round-trip (case 4) picture.
- lesson.md:352 (Yleinen virhekäsitys) — "kappale voi olla edellä ja liikkua silti hitaammin" says "ahead" without a direction. The motion-graph guardrail says to use "ahead" only for motion in the positive direction and to say so. Add "positiiviseen suuntaan katsottuna" or say "suuremmassa paikassa".
- assets/sims/fy4/fy4-1/sim.js:1019 — the playback-pace control is labelled "Nopeus", the same word as the physics quantity the lesson teaches. The code comment already says "Nopeus (toisto)": use that label, or "Toistonopeus".
- lesson.md:116 hero — the picture shows a closed loop round a lake (a 2D path), while the text explains the idea with a straight-line round trip. This is acceptable: a closed path has zero displacement. One clause in the text that links the loop to Δx = 0 would join the two.

## Checked
- I recomputed every inquiry number and the worked example in one script and compared them with lesson-answers.py; all agree: 4,0 and −3,0 m/s; least-squares slope 1,494 ± 0,029 m/s, intercept 4,10 m (the figure starts at 4,1 m); the distractors 1,91, 1,3 and 0,67; sledge 39 m (x₀ = −11 m; distractors 50, 74 and 5,0); 13 m and 4,8 s; 2,5 m/s, 170 m and 9 km/h; 15, 7,5 and 0,25 km/h; exit ticket −8 m; meeting at 6 s, 12 m; path 16 m.
- The changed option figures for prediction 1 (all four): the slopes match the sim's model (A 2 m/s, B 4 m/s); each figure shows exactly what its option text says; the colours match the sim (A orange, B blue); exactly one option is correct.
- Figures I measured to scale: displacement (40 px/m, +6 m and −5 m), jogger graph (20, 120 and 170 m at 0, 40 and 60 s), robot data (points and fitted line), round trip E (8 m, 4–6 s), graph-slope triangle on its line. The round-trip figure says "ei mittakaavassa".
- sim.js implements x = x₀ + vt for all four cases. Case 4 gives Δx = 0 and path 16 m. simState gives xA and x2 for the three experiments; each experiment locks tapaus and varies t. The sim's model box states its limits (constant velocity, no acceleration, no friction).
- Predictions 1–3 and experiments 2–3: one correct option each; every distractor's feedback gives the right physics and the right model numbers.
- Definitions (siirtymä, matka, nopeus, vauhti, keskinopeus) match the glossary; the vector notation uses an overline; the condition of x = x₀ + vt (uniform motion) is stated.
- The worked example solves symbolically first; using x = x₁ + vt is justified because t₁ = 0; the rounding is justified.
- The robot task follows the guardrail: the slope is read from two points on the fitted line, and the data is labelled example data.
- check-1, check-2, the exit ticket and the Etsi virhe task agree with the theory.
- Scope: tasainen suoraviivainen liike and graph reading, which are in FY4's central contents.
