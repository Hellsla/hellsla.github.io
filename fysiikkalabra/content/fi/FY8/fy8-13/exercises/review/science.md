VERDICT: PASS
CONTENT-HASH: 8949e6264e0fa425

## Blocking

## Polish
- exercises/exercises.json:301 (fy8-13-L3-04, answer 58, tolerance 0,02) — the page's check (`virhe.js` flJudge: the larger of 2 %, the tolerance and half a unit of the shown "58") accepts $59\,\tfrac{\text{Bq}}{\text{m}^3}$ as correct (|59 − 58| = 1 ≤ 1,16). That is the rounded-up value the solution calls unsafe ($59 → 2{,}009\,\text{mSv}$). The 2 % floor is the site's grading rule, and 59 differs from the target by only 0,4 % (still 2,0 mSv to two figures), so this is not a physics error. Fix (optional): accept it as it is, or move the check value to e.g. 57,8 (accepts 58 and 58,75, rejects 59). The teacher decides.
- exercises/exercises.json:105 (fy8-13-L2-02) — the task asks "ennen kuin annos on $100\,\mu\text{Sv}$" but never calls 100 µSv a limit, while the solution's rounding reason rests on "annosraja … on enimmäisarvo". Fix: "… ennen kuin annos saavuttaa enimmäisarvon $100\,\mu\text{Sv}$?" or similar.
- exercises/exercises.json (fy8-13-L2-10, carried over) — graph $d_{1/2} = 5{,}0\,\text{cm}$ against the lesson's ~4 cm for Cs-137; a clause saying the source differs.

## Checked
- Hash 8949e6264e0fa425 (`reviews.py hash fy8-13 --exercises`) at the start and the end.
- answers.py run and compared with exercises.json: all 22 numeric answers within tolerance.
- Own recompute: L2-02 $t = \tfrac{H}{\dot H_1}(r_2/r_1)^2 = 4{,}1667\,\text{h}$ → 4,1 h (98,4 µSv; 4,2 h gives 100,8 µSv). L3-05 $\dot H = 10{,}61\,\mu\text{Sv/h}$, $t = 2{,}357\,\text{h}$ → 2,3 h (24,4 µSv; 2,4 h gives 25,5 µSv). L3-04 d $c = 58{,}75$ → 58 (1,97 mSv; 59 gives 2,009 mSv). Every rounding is down, to the safe side, as the guardrail says for an "enintään" value.
- Check simulated with flJudge (step from the shown answer): L2-02 accepts 4,1667 and 4,1; 4,2 is "Lähellä", not correct. L3-05 accepts 2,357 and 2,3; 2,4 is "Lähellä". L3-04 accepts 58,75 and 58, and also 59 (Polish 1).
- New reasonableness rows $H = \dot H t \le$ limit are real checks with right numbers (98,4 ≤ 100; 2,3 · 10,6 = 24,4 ≤ 25).
- L3-05 and L3-04 d task texts say "enintään", so the safe-side reason holds there.
- L1-06 feedback and solution Periaate: "keskimääräistä pitkän aikavälin terveysriskiä" matches the glossary's definition of effective dose; only one option is still correct.
