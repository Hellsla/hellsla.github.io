VERDICT: PASS
CONTENT-HASH: 4af0f192ef8ecb79

## Blocking

## Polish
- content/fi/FY1/fy1-3/exercises/exercises.json:313 and solutions.md:209 (L2-08) — The text calls the within-series spread "yli viisinkertainen" the 0,06 s difference. It uses the full ranges 0,4 s and 0,3 s, and 0,3/0,06 = 5,0, which is not "yli". The lesson also measures spread with the half-range (0,20 s and 0,15 s, ×3,3 and ×2,5). (Minor; A, small) — fix: "vaihteluvälin puolikkaat 0,20 s ja 0,15 s ovat 2,5–3-kertaiset eroon verrattuna".
- solutions.md:120 (L3-03 Järkevyys) — "0,6 mm on työntömitalle uskottava". A calliper zero error is normally a few hundredths of a millimetre; 0,6 mm is only plausible with dirt or damage. (Minor) — fix: "uskottava esimerkiksi lian tai vaurion vuoksi" or "suuri, joten syy kannattaa etsiä".
- solutions.md L1-02 Järkevyys — Concludes "syy on todennäköisesti systemaattinen" from a single reading. (Minor; C) — fix: say that a repeat with a reference value would show it.

## Checked
- One script recomputed all 21 numeric answers with my own formulas. Every one agrees with answers.py and exercises.json to within 0,2 %. Tolerances let a student who rounds to the data's figures pass (L1-03 0,4 s, L2-01 5 %, L1-09 1,2 %, L2-09 0,0025 %).
- L2-05: sum 145,61 s, T = 1,820 s ± 0,015 s. 33⅓ rpm gives 1,800 s, which really does lie just outside (1,805). L2-06: B mean 50,02 ml; half-ranges 0,15 ml and 0,55 ml.
- L2-07: N ≥ 13,3 → 14; N = 13 gives 1,03 %. The assumption that the uncertainty is independent of duration is stated in the task.
- L3-01: sign of the start and stop delays: −0,18 + 0,12 = −0,06 s. L3-02: 2 µm, and 0,1 mm paper thickness is realistic.
- L3-04: 2,41 s without the outlier (the cause is recorded) and 2,48 s with it. Half-ranges 0,03 s and 0,295 s. The outlier rule follows the guardrail wording.
- L3-05: gap 0,04 g/cm³. The non-overlap conclusion is hedged ("arvioita, eivät varmoja rajoja"). The 2,66 counter-example is correct.
- L2-09 OPERA: t = 2,435 ms, 2,46·10⁻⁵, c·Δt = 18 m ≈ 90 × 20 cm. Classifying the error as systematic is right (the fibre connector), and the later Gran Sasso results are stated correctly.
- L1-06 and L2-08 choices: exactly one correct option in each. The distractor feedback is correct, including viewing direction (random vs systematic) and "ei voida osoittaa ≠ yhtä suuret".
- pendulum-dots figure: the values 12,2…12,9 s are readable on the 0,1 s grid and the alt text gives them. The illustrations carry no numbers.
- Symbols, the rounding rule (one figure, two if it starts with 1) and the scope agree with the brief's lesson.

## Scores
- 1 Physics and mathematical correctness: **4**. All physics and answers correct; one small numeric overstatement in L2-08's feedback.
- 6 Experimental reasoning (physics of models and uncertainty): **5**. Reference-value correction, outlier handling, interval comparison and reaction-time design are all modelled correctly.

Findings: three Minor, none Critical or Major.
