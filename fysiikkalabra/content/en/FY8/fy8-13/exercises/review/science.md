VERDICT: PASS
CONTENT-HASH: 90a59599c7cac539

## Blocking

## Polish
- exercises/exercises.json:301 (fy8-13-L3-04, answer 58, tolerance 0.02) — the page's check (`virhe.js` flJudge: the larger of 2 %, the tolerance and half a unit of the shown "58") accepts $59\,\tfrac{\text{Bq}}{\text{m}^3}$ as correct, the rounded-up value the solution calls unsafe ($2.009\,\text{mSv}$). Site-wide 2 % rule and only 0.4 % over the target, so not a physics error. Fix (optional): leave it, or move the check value to e.g. 57.8 (accepts 58 and 58.75, rejects 59). Same as fi.
- exercises/exercises.json:105 (fy8-13-L2-02) — the task says "before the dose is $100\,\mu\text{Sv}$" without calling it a limit, while the solution's rounding reason is "the dose limit … is a maximum". Fix: "before the dose reaches the maximum allowed $100\,\mu\text{Sv}$?".
- exercises/exercises.json (fy8-13-L2-10, carried over) — graph $d_{1/2} = 5.0\,\text{cm}$ against the lesson's ~4 cm for Cs-137.

## Checked
- Hash 90a59599c7cac539 (`reviews.py hash fy8-13 --exercises --lang en`) at the start and the end.
- answers.py run against this exercises.json: all 22 numeric answers within tolerance; the en answers equal the fi ones.
- Own recompute: L2-02 4.1667 h → 4.1 h (98.4 µSv; 4.2 h gives 100.8 µSv); L3-05 10.61 µSv/h, 2.357 h → 2.3 h (24.4 µSv; 2.4 h gives 25.5 µSv); L3-04 d 58.75 → 58 Bq/m³ (1.97 mSv; 59 gives 2.009 mSv). All rounded down to the safe side.
- flJudge simulated: L2-02 accepts 4.1667 and 4.1, 4.2 only "close"; L3-05 accepts 2.357 and 2.3, 2.4 only "close"; L3-04 accepts 58.75, 58 and 59 (Polish 1).
- Reasonableness rows $H = \dot H t \le$ limit: numbers right, real checks.
- L3-04 d and L3-05 task texts say "at most", so the safe-side reason fits.
- L1-06 feedback and Principle: "average long-term health risk" is correct for the sievert (effective dose); exactly one option correct.
