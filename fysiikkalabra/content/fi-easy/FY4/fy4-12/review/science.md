VERDICT: PASS
CONTENT-HASH: cbaaf8d75aec5ff0

## Blocking

## Polish
- assets/sims/fy4/fy4-12/sim.js:1243-1244: both arrow lengths are `|v|·2,8 + 6` px and `|a|·16 + 6` px, so the length grows with the magnitude but is not proportional to it. The howto says "Nuolen pituus kertoo suuruuden", which is still true as an ordering. This was already so before this change. Fix (optional): drop the +6 offset, or keep it as it is.
- assets/sims/fy4/fy4-12/sim.js:1242: in case 5 the drawing still shows a car and a cyclist, while the howto and exp-3 call them a bus and a runner. The howto states this, so the physics is not affected. Fix (optional): leave as it is.

## Checked
- The full packet: lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, the guardrails. I also read `git diff origin/main -- assets/sims/fy4/fy4-12/sim.js`: pos, vel, meetings, CASES and simState are unchanged; the diff touches drawing only, plus `tx` using the page's decimal sign (the fi-easy page shows a comma, as before).
- One script (recompute_fy412.py) recomputed every number with its own formulas and compared it with lesson-answers.py. All agree: 12 s/36 m; 6,0 s/36 m/12 m/s; the 9 m areas; 8,0 s/64 m/16 m/s/−2,0 s; greatest lead 25 m at 3,0 s; case 1 10 s/50 m (40 m and 20 m); case 4 −10 s (30 m vs 70 m); case 5 1,55 s/6,45 s; transfer task 24 m/s (mistakes 12, 96, 8); check-2 6,0 s (mistakes 15, 30, 10); retrieval task 25/50/10.
- The sim's meeting roots for cases 1–5 from my own quadratic match the text (case 4 none, case 5 two). The case 5 gap at 0/2/6/7 s is −5/+1/+1/−1,5 m: two sign changes, as the exp-3 feedback says.
- Experiment setups: tapaus is locked and only t varies. The slider step of 0,5 s reaches 3, 8 and 10 s. simState gives xA, xB, vA, gap and meetings (meetings counts up to tmax).
- Figures tilanne, kohtaus, kaava, vt and esimerkki are to scale: I checked the pixel coordinates against the axes, and the vt areas are 9 m each.
- The guardrail on the higher line: the text uses the prescribed words and limits "ahead" to motion in the positive direction. The calc box says the same for the gap.
- Each prediction has exactly one correct option, and every distractor's feedback is correct (pred-1…3, exp-3, ei-kohtaa, virhe, check-1).
- The worked example is symbolic first, the right root is chosen and the reasonableness check is real. The model answers, the exit ticket and the summary agree with the theory.
- The sim screenshots at 1280 px and the exp-2 capture at 390 px: the ruler markers and vehicles sit at the correct x, and the readout values are right.
- The hash was cbaaf8d75aec5ff0 at the start and at the end.
