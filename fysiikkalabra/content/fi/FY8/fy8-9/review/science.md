VERDICT: PASS
CONTENT-HASH: 9f22247348151155

## Blocking

## Polish
- inquiry.json `sovitus` solution, Sijoitus row — 0,69315 : 0,01013 is 68,43, not the printed 68,45 (that comes from the unrounded C = 0,010127) — write $C = 0{,}010127\,\tfrac{1}{\text{s}}$ in the reading and the substitution; the answer 68,4 s stays.
- lesson-answers.py `ex-factor` comment says 0,17750; the value is 0,17754.

## Checked
- This round's correction in tarkistus-3 ("aktiivisuus on häviävän pieni") is right: about 1460 half-lives in a year; 43 900-fold half-life ratio; 97,7 % of the Cs-137 left.
- One script recomputed the numbers: worked example 97,6 MBq (2,4938; 0,17754), λ(Tc-99m) 3,20·10⁻⁵ 1/s, virhe 4,33 and 6,24·10¹⁰ (31 %), Ba-137m 152 s against 153 s.
- Own least-squares fit of the Pa-234m table: C = 0,010127 1/s, A = 376,6, B = 5,54, T½ = 68,4 s; mistakes 98,7, 71,8, 0,0101 and 69,5 are right.
- The simulation's generator run in Node: 1600/792/399/208; 7, 12, 13, 7, 10; 792, 800, 783, 815, 805, as every feedback and the model answer say.
- Picture "ydin": exactly 100, 52 and 28 orange discs, as labelled. Decay curve points at 1/2, 1/4, 1/8.
- koe-1–3 vary one parameter and lock the others; simState gives N and frac.
- One correct option in each choice item; distractor feedback right.
- No-memory property, λT½ = ln 2, A = λN, solving for time, background term B: right, conditions stated.
- Scope: within FY8 and its TVT goal.
