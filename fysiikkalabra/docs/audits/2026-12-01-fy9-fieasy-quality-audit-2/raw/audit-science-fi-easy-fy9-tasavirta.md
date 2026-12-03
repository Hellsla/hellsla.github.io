VERDICT: PASS
CONTENT-HASH: 97024b7e8bc1482a

Audit (full), fi-easy/fy9-tasavirta: unit.md, inquiry.json, teacher.md and the Sovella set (tasks.json, solutions.md, answers.py, figures.py). I also checked it against NOTES.md §12: the Selkeä suomi wording did not change any physics.

## Critical
None.

## Major
None.

## Minor
1. **E means two things (consistency, B).** unit.md:137 says energy uses W because E is the source voltage. Energy is still written E in five places: inquiry.json:13 (`prior`: "energia $E = Pt$"), inquiry.json:389 and :406 (keitin hint and solution), tasks.json:834/846 (s6-b, $P = E/t$), and tasks.json:905/917 with solutions.md:443 (s6-d, $E = cm\Delta T$). The same unit uses E for the source voltage in s1-d, s2-c and s3. Use W for energy.
2. **inquiry.json:63 (lt-2 correct feedback).** "Lampun yli ei ole jännitettä" should say *melkein* ei jännitettä, as the option text does. The current is only almost zero.
3. **tasks.json:861 (s6-b reasonableness).** The rubric calls 67 W "vähän alle sata wattia". The solution (solutions.md:427) says 2 % of the heater power. Make the rubric match the solution.
4. **tasks.json:894 (s6-c units_precision).** The detail asks for the heating time of about 7,0 h, but part c does not ask for it. Move it to the solution's Järkevyys only.
5. **tasks.json:750 and solutions.md:384 (s5-c).** The 2 V range example assumes a resolution of 0,001 V and the same ±(0,5 % + 2 numeroa) spec. The task text (tasks.json:658) gives the spec only for the 20 V range, so the assumption needs to be stated (B).
6. **solutions.md:208 (s3-a).** It says the points deviate from the line by "noin 0,01 V". The fitted line's largest residual is 0,017 V, so "enintään noin 0,02 V" is accurate.
7. **solutions.md:427 (s6-b).** "Vuodessa häviöenergiaa kertyy yhtä paljon kuin kuukauden lämpimään veteen" is only true if one full tank (19,2 kWh) is reheated every day: 576 kWh against 584 kWh. That condition is not stated.
8. **unit.md:85 (hook answer, C/B).** The 200 h and 22 h figures assume the whole 100 Ah can be used. s2-b states this assumption; the hook does not.

## Checked
I recomputed every number in one independent script, using the model curve of fy6-3 lamp-curve and least-squares fits. The flags were rounding only.
- **Hook:** 4,5 A, 22 h, 200 h.
- **Inquiry:** lt-1 to lt-6. Each has exactly one correct option, and every distractor's feedback is right.
- **aineisto:** slope 7,07 Ω/m, R₀ 0,30 Ω, ρ 0,50 µΩ·m (constantan). The 1,999 and 0,5203 entries in `mistakes` and the 22 % are correct.
- **Other inquiry items:** virhe-teho, lue-kuvaaja (0,15 A at 1,0 V and 0,25 A at 3,0 V on the curve), akkuvertailu 281/99 Wh, kaksi-vastusta 12/48 W, kaynnistys 16 mΩ (mistakes 68 and 84), sekakytkenta 0,40 A, paahdin 7,11 m (mistakes 28,44, 460 and 0,0309), keitin 2,09 € (mistakes 125,1, 0,6952 and 208,6), tarkistus 1 to 3 (8,0 V; 4,58 V; 1320/530 Ω, 0,12 A, 20/8 W).
- **s1–s8:** all answers and intermediate values agree with mine, for example s1-d 136 W (84 %), s2-d 85,7 %, s3 fit 4,625 V and 0,727 Ω (line at 1,20 A is 3,75 V), s3-c 6,3 A, s3-d 4,11 W (83 %), s5 ±9/±4/±3 Ω, s6 6,4 h, 2,745 kW and 2,33 kWh, s7 9,5/12/4,0 Ω (curve 0,208 A at 2,0 V), s8 0,30/0,10/0,20 A, 1,8/3,6 W, 1,35 W.
- **Rubrics:** every part's points add up, and the total of 125 matches teacher.md.
- **Figures:** the siirto-mixed topology matches s8.
- **Models and scope:** the internal-resistance model's conditions ($E$ and $R_\text{s}$ constant, charging direction) are stated. Ohm's law is tied to constant temperature, and the Joule forms are said to hold only for resistors. Nothing goes beyond FY1–FY8.

## Scores (1–5)
Definitions 5 · Models and conditions 4 · Causality 5 · Quantitative 5 · Simplifications (§12) 5 · Internal consistency 3 · Assessment 4
