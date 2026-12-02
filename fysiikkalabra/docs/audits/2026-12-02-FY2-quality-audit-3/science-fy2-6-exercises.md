VERDICT: PASS
CONTENT-HASH: c5e3f249e10f5fbe

# Science audit fy2-6 exercises (fi): full, round 1
The hash was the same at the start and the end. No Critical or Major findings.

## Blocking
(none)

## Polish
- [Minor] exercises/solutions.md:293 (L3-02, Järkevyys): "$4{,}7 : 1{,}7 \approx 2{,}8$" while the answer is 2,7. Rounding the intermediates first moves the ratio (4,73/1,73 = 2,73). Fix: use 4,73 : 1,73 ≈ 2,7.
- [Minor] solutions.md:339 (L3-04 b): the rounding reason "kaksi merkitsevää numeroa kuten tuulivoiman nimellistehossa 9,0 GW" names the wrong datum. Part b) does not use 9,0 GW; what limits it is the tables' one decimal. The same applies at :272 (L3-01), where the reason should be the consumption $11\,\text{GW}$.
- [Minor] exercises.json:170 (L2-02): the answer field holds 8750, but the solution (:129) gives 8800 to two significant figures. Both are inside the 2 % tolerance. Fix: store 8800 so the field matches the solution.
- [Minor] solutions.md L2-08 Järkevyys: the check estimates the total rated power as 3 · 2,30 ≈ 6,9 GW and about 1400 turbines. The lesson's own figure is about 8 GW at the end of 2024. The order-of-magnitude check holds, but the two numbers disagree without a word of explanation. Fix: add "(todellisuudessa noin $8\,\text{GW}$ vuoden lopussa; kapasiteetti kasvoi vuoden aikana)".
- [Minor] exercises.json:280 (L2-07): the emission factors 820, 45, 12 and 12 g/kWh are in fact IPCC 2014 medians, but the task labels them "esimerkkiaineisto". The FY2 scope prefers real values with a named source. Fix: credit the source "IPCC 2014, mediaanit".

## Checked
- One script recomputed all 20 numeric answers from the task data with my own formulas. Every stored answer is within its tolerance of my value: largest gap 2,4 % for L3-05 (tolerance 3 %) and 1,8 % for L1-08 (2750 against 2800).
- L1-09 options: 1734 houses → 2000; each distractor reproduces its error (1,7; 173; 5256).
- L3-05: wind 16,6 and nuclear 10,6 €/MWh; 3469 t and 113 530 t.
- L3-04: 489,6 GWh, 32,4 %, others' maximum 6,7 GW on Thursday; Sunday −0,5 GW correctly read as a surplus; the energy cross-check 537 against 538 GWh holds.
- L2-05: 2,21 % → 25,0 %, a change of 22,8 points; fuel-based thermal power fell the most (14,5 TWh).
- L2-06: A 32 %, B 29 %, C 33 %; the student's error is named correctly.
- L1-10: 7200 MJ at 10 MJ/kg gives 720 kg; tolerance 4 % (MAFY value not opened).
- answers.py lines compute the physics of each task text.
- Solutions are symbolic first, then substituted, then checked for reasonableness; within FY2 scope.

## Scores
1 Physics and mathematical correctness **4**: all answers are right; a few rounding reasons and one check are imprecise, with no wrong picture.
6 (data and models) **4**: data and error-analysis tasks (L2-05, L2-06, L3-04) are well built and the data is labelled; one real dataset is labelled as an example without its source.
