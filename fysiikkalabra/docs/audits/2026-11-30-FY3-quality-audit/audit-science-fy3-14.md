VERDICT: FAIL
CONTENT-HASH: 1c5432d0afe46711
Mode: audit (full)

## Blocking
- lesson.md:211 (Esimerkki, Järkevyys) — **A, Major**: the text says "sulaminen vie kaksi kolmasosaa veden luovuttamasta lämmöstä ($16{,}7\,\text{kJ}$ lämmöstä $25{,}1\,\text{kJ}$)". But 25,1 kJ is $Q_\text{v}$, the heat the water *could* give off if it cooled to 0 °C. In this example the water stops at 6,05 °C. The same paragraph then says "vesi luovuttaa yhteensä ≈ 18,8 kJ" (recomputed: 18 803 J). So melting takes 16,7/18,8 ≈ 89 % of the heat the water actually gives off, not two thirds. The check contradicts itself and blurs $Q_\text{v}$ with the heat actually transferred. — Fix: "sulaminen vie kaksi kolmasosaa lämmöstä $Q_\text{v}$, jonka vesi luovuttaisi jäähtyessään $0\,{}^\circ\text{C}$:seen", or give 16,7 kJ of 18,8 kJ (≈ 90 %).

## Polish
- lesson.md:3 (Miksi) — Minor, B: "vaikka jää itse on vain nollan asteen lämpöistä". Ice from a freezer is usually about −18 °C, and the lesson itself uses −18 °C (check-c2) and −20 °C (ennuste-2). — Fix: "vaikka jää on vain vähän juomaa kylmempää", or state that the cubes are 0 °C ice.
- lesson.md:82 (case 3) — Minor: "osa vedestä voi jäätyä". When $Q_\text{v} < Q_\text{j,läm}$, some water must freeze, and case 4 is the case where all of it freezes. — Fix: "osa vedestä jäätyy".
- inquiry.json:161/168 and 232/239 (koe-1, koe-2) — Minor, consistency: the answer fields are 26.6 and 12.6, and ennuste-1's feedback says 26,6 °C. The solutions' "Vastaus" lines give 27 °C and 13 g "kaksi merkitsevää numeroa". — Fix: use the same precision in all of them.
- lessons/FY3/fy3-14/ — Minor: there is no lesson-answers.py, so no file computes the lesson's and inquiry's numbers. All of them recompute correctly (below). — Fix: add the file.

## Checked
- One script recomputed every number with my own four-case solver:
  - figures: 25,1/2,1/33,4/35,5 kJ; 24,7 g of ice left; limit 26,57 °C; 40,07 °C at 80 °C;
  - example: Q_v 25 140 J, Q_j 17 540 J, T 6,05 → 6,0 °C, 19,3 °C without s;
  - misconception: 15 °C and 24,7 g;
  - ennuste-2: 5,9/18,5/12,6 g and 31,4 kJ;
  - koe-1: 62,4 g and 10,1 °C;
  - virhe: −25,6 °C, 75 g melted, 0,225 kg left;
  - siirto: 39,9 g (distractors 43,9 and 438);
  - tarkistus-2: 40,06 °C (distractors 56 and 35);
  - exit ticket: 66,8 kJ and 12,5 g.
- The (T_v, T) graph is to scale: the kink is at x 252,8 (26,57 °C), and the end point is 40,07 °C at 80 °C. The energy-balance bars are to scale (capture fig-3).
- The boundary cases follow the guardrails: Q_j,läm ≤ Q_v ≤ Q_j gives 0 °C, the equality case is handled, and the all-water-freezes case is kept. Melting is explained as interaction energy.
- sim.js uses the same four cases. The case-4 formula is checked: it is the energy balance, with a negative numerator. The time constant is called illustrative. Both experiments isolate their varied parameter, and simState gives Tf and iceLeftG.
- Every choice item has exactly one correct option. check-c2's distractors and their feedback are physically right.

## Scores
- 1 Physics and mathematical correctness: 3. The theory, tasks and sim are correct. One A error sits in the worked example's reasonableness check, and there are small consistency gaps.
- 6 Experimental reasoning (physics): 4. The variables are isolated, the values are labelled as model values, and the conclusion separates the model from a real calorimeter.

Findings: Critical 0, Major 1, Minor 4.
