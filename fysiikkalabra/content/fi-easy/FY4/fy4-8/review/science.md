VERDICT: PASS
CONTENT-HASH: 2af6e5d69798dec7

## Blocking

## Polish
- inquiry.json (simulaatio.text) — the text says "Vasemmalla on tilannekuva … Oikealla ovat … palkkeina", but on a phone (sim-390 shot) the scene sits above the bars. Fix: "Vasemmalla (puhelimessa ylhäällä) … oikealla (alhaalla)", or drop the directions.
- inquiry.json (pred-3, curved-track distractor) — "Pidempi rinne on myös loivempi" is true only on average: at $h_1 = 10\,\text{m}$ the arc starts at about 58°, steeper than the 45° ramp. Fix: "keskimäärin loivempi". Carried over from the previous round.
- assets/sims/fy4/fy4-8/sim.js:1080–1082 — the new horizon hills reach about 3,9 m on the scene's scale, behind the measuring pole. They read as scenery, and the pole's 0 m is still the grass line and the valley floor, so they do not mislead. Keep them low if they are changed later.

## Checked
- I read the whole packet: course, slot, glossary, lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, screenshot list and guardrails. I opened the screenshots sim-1280 and sim-390.
- `git diff origin/main...HEAD -- sim.js` changes only drawing: sky, hills, grass, supports, rail, car and riders, the velocity arrow's head, gradient bars and the panel edge. These are unchanged: geo, rampLen, step (RK4, a = −g·dy/du − F/m), restart, controls, adapter, readout and simState.
- Bars: the lengths are still Ep·k, Ek·k, Em·k and −W·k, with k = (zero−top)/E_mek0. The new hh < 0.5 px skip hides only bars under half a pixel. The W clip never cuts a bar, because |W| ≤ E_mek0.
- Velocity arrow: the tip is still at Lv ∝ v along the track tangent, pointing the right way on both ramps. No arrow is drawn when v ≤ 0,05 m/s.
- Scene scale: wide layout 7,5 px/m. The pole (0–20 m), the track top (20,5 m) and the track's ends (x = ±24 m) fit the panel. h1 and h2 are drawn at the right heights: the car is at 10 m at t = 0 in both shots.
- One script recomputes the model with my own integrator (semi-implicit Euler, 0,5 ms steps):
  - v_pohja: 14,01 m/s for every mass and both tracks.
  - At 200 N: h2 = 7,66 m, s = 45,9 m, ΔE_mek = −F s = −9,19 kJ, so E_mek falls from 39,2 to 30,1 kJ. At 100 N: −4,74 kJ.
  - These agree with lesson-answers.py and with every number in pred-1/2/3, exp-2 and johtopaatos.
- The same script recomputes the rest, and every value agrees with the texts:
  - Worked example: −645,44 J ≈ −6,5·10² J, 9,90 m/s, 41 %, 27 N against a weight of 314 N.
  - Cart: 36 J and 6,0 m/s.
  - Siirto: 4,852 m/s, with mistakes 23,544, 3,431 and 11,772.
  - Check-2: 14,69 m/s, with mistakes 18,79, 11,72 and 215,82.
  - Etsi virhe: 4,17, 6,44 and 5,42 m/s.
- Experiments: each locks every parameter except the varied one, and simState gives vpohja, h2, s and dEm at those values.
- Guardrail items 1–7 (definitions, the law's conditions, energy going to internal energy, signs of work, one correct option per question, consistency): no new findings.
- The hash was the same at the start and at the end.
