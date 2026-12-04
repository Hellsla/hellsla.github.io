VERDICT: PASS
CONTENT-HASH: c6a48e393b5fb533

## Blocking

## Polish
- exercises/exercises.json:301 (fy8-13-L3-04, answer 58, tolerance 0,02) — the page's check (`virhe.js` flJudge: the larger of 2 %, the tolerance and half a unit of the shown "58") accepts $59\,\tfrac{\text{Bq}}{\text{m}^3}$ as correct, the rounded-up value the solution calls unsafe ($2{,}009\,\text{mSv}$). Site-wide 2 % rule, 0,4 % over the target: not a physics error. Fix (optional): leave it, or move the check value to e.g. 57,8 (accepts 58 and 58,75, rejects 59). Same as fi.
- exercises/exercises.json:105 (fy8-13-L2-02) — the task asks "ennen kuin hänen annoksensa on $100\,\mu\text{Sv}$" without calling it a limit, while the solution's rounding reason is "annosraja … on enimmäisarvo". Fix: say in the task that $100\,\mu\text{Sv}$ is the largest allowed dose.

## Checked
- Hash c6a48e393b5fb533 (`reviews.py hash fy8-13 --exercises --lang fi-easy`) at the start and the end.
- answers.py run against this exercises.json: all 22 numeric answers within tolerance.
- Own recompute: L2-02 4,1667 h → 4,1 h (98,4 µSv; 4,2 h gives 100,8 µSv); L3-05 10,61 µSv/h, 2,357 h → 2,3 h (24,4 µSv; 2,4 h gives 25,5 µSv); L3-04 d 58,75 → 58 Bq/m³ (1,97 mSv; 59 gives 2,009 mSv). All rounded down to the safe side, as the guardrail says.
- flJudge simulated: L2-02 accepts 4,1667 and 4,1, 4,2 only "Lähellä"; L3-05 accepts 2,357 and 2,3, 2,4 only "Lähellä"; L3-04 accepts 58,75, 58 and 59 (Polish 1).
- Reasonableness rows $H = \dot H t \le$ raja: numbers right, real checks.
- L3-04 d and L3-05 task texts say "enintään", so the safe-side reason fits.
- L1-06 feedback and Periaate: "keskimääräistä pitkän aikavälin terveysriskiä" matches the glossary; exactly one option correct.
