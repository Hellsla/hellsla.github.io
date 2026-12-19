VERDICT: FAIL
CONTENT-HASH: 07f105b11ca5333c

## Blocking
- inquiry.json:112 (`simulaatio.calc`) — **B**: "jokainen ydin hajoaa missä tahansa lyhyessä aikavälissä $\Delta t$ todennäköisyydellä $\lambda \Delta t$" holds only for a nucleus not yet decayed. Seen from $t = 0$ the probability is $\lambda e^{-\lambda t}\Delta t$. Memorylessness is the lesson's key idea, and lesson.md:126 states it with the condition. — fix: "jokainen vielä hajoamaton ydin hajoaa seuraavassa lyhyessä aikavälissä $\Delta t$ todennäköisyydellä $\lambda \Delta t$, oli se säilynyt kuinka kauan tahansa".

## Polish
- lesson.md:275 — $A$ is the fitted count (background removed) of the window that starts at $t = 0$. "jakson alkaessa" would make that exact.
- inquiry.json `tarkistus-3` model — "pudonnut nollaan" → "käytännössä nollaan", to match the same sentence.

## Checked
- I recomputed everything in one script with my own formulas. Example: 97,65 → 97,6 MBq. Tc-99m: λ = 3,20·10⁻⁵ 1/s. Etsi virhe: 4,33·10¹⁰ vs 6,24·10¹⁰, 31 %. tarkistus-3: 43 900×, 1459 half-lives, 97,7 % left. Exit ticket 1/8. Hook 740/370/185.
- Sim RNG run in Node from the sim.js code: koe-1 gives 1600/792/399/208. koe-2 gives 7, 12, 13, 7, 10. koe-3 gives 0,489–0,509. These match the feedback, model answers and lesson-answers.py.
- Pa-234m: my own least-squares fit of the task table gives C = 0,010127, B = 5,54, so T½ = 68,45 → 68,4 s. The mistakes are right: 98,7 (1/C), 71,8 (no B), 69,5 (outside the 1 % tolerance). Ba-137m: 151,9 vs 153,1 s.
- Figures match their formulas: decay curve pixels, Ba points and fitted curve, activity graph (720 kBq, 5,0 h; 180 at 10 h, 45 at 20 h).
- Sim: exponential lifetimes are memoryless. simState gives N and frac. Each experiment locks everything but its varied parameter. The model box states the limits.
- Predictions: exactly one correct option in each, and every distractor's feedback is right.
- Half-life table matches NuDat after rounding; the I-131 rounding is explained. The scope is FY8's.
- Hash unchanged at the start and the end.
