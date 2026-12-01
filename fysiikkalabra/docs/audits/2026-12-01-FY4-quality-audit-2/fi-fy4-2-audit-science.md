VERDICT: PASS
CONTENT-HASH: 8df177d66909339f

## Blocking

## Polish
- inquiry.json:616 (exp-3 prompt) — the tangent's right end is given as $(4{,}2\,\text{s};\, 16\,\text{m})$, but hint 3 and the solution use $16{,}2\,\text{m}$. The sim draws it at exactly 16,2 m (±1,2 s around $t = 3\,\text{s}$, $x = 9 + 6\cdot1{,}2$). With 16 m the slope is 5,92 m/s, which is inside the 5 % tolerance, so the task is still right — give 16,2 m in the prompt too (Minor).
- inquiry.json:681 (putoaminen, Vastaus) — "kolme merkitsevää numeroa kuten matkoissa": the first distances (0,002 m, 0,018 m) have one or two figures. The reason is really the millimetre resolution together with the large distances. Say it that way (Minor).
- inquiry.json:521 (exp-2 intro) — $v_0 = 6\,\text{m/s}$, while pred-2 and the feedback use $6{,}0\,\text{m/s}$. Make them the same (Minor).
- pics/fy4/fy4-2-hero.webp — the stone intervals measure about 31 : 102 : 158 : 232 px (≈ 1 : 3,3 : 5,1 : 7,5), close enough to the stated 1 : 3 : 5 : 7. The blue arrows (≈ 35, 48, 72, 104 px) do not grow "joka kerta yhtä paljon" as the aria-label says. Either redraw them or soften the alt text (Minor; not a physics error at the hero's level).

## Checked
- I recomputed every lesson and inquiry number with my own formulas (numpy polyfit for the free-fall data: A = 4,884, B = 0,126, C = 0,0013, a = 9,77 m/s², −0,4 % from g). The hook, retrieval, pred-1/2, exp-1/2/3, the worked example (9,44 s; 8,72 m/s; root −25,4 s), Etsi virhe (24 m), siirto (1,875 → 1,9 m/s², rounded up as a "vähintään" value), check-2 (32 m) and check-3 (4,9 m; 14,7 m) all agree with lesson-answers.py.
- Every choice item (pr-nopeus, pred-1, pred-2, exp-2, virhe, check-1) has exactly one correct option, and each distractor's feedback names the right reason. The numeric mistakes (9,0; 6,0; 3,0; 4,88; 10,4; 3,75; 0,05; 48; 16; 0,5) are the errors they describe.
- Sign of acceleration and speeding up or slowing down, a ≠ 0 at v = 0, the signed area (v < 0 counted negative), the tangent vs the secant: consistent across the theory, the Tiivistelmä, the misconception section, the exit ticket and the model answers.
- The free-fall claims carry "ilmanvastus pieni" everywhere. 1 : 3 : 5 : 7 is stated for a body starting from rest.
- sim.js implements v = v₀ + at, x = v₀t + ½at² with x₀ = 0. The tangent has slope v, and the area is split exactly at v = 0. simState has x and v; the setups exp-1/2/3 lock v₀ and a and vary t. Return to the origin at 6 s is within T = 6 s. The model box states its assumptions.
- Strobe figure: the intervals measure 1 : 3 : 5 and 5 : 3 : 1, the v arrows change by equal steps, and a is constant and points against the motion while braking. This matches its caption.
- figures.py check-tv (2,0 → 6,0 m/s over 8,0 s) and fall-points (the table's nine points) match the task data.
- The worked example is solved symbolically first, and its reasonableness check is real (mean velocity × t = 60 m).

## Scores
- 1 Physics and mathematical correctness: 5. No errors and no missing conditions. Only a 16 vs 16,2 m data mismatch, which stays inside the tolerance.
- 6 Experimental reasoning (physics of models and data): 5. The quadratic fit is justified, B is read as the initial speed, the one-point mistake is explained by v₀ ≠ 0, and simulated values are called model values.
