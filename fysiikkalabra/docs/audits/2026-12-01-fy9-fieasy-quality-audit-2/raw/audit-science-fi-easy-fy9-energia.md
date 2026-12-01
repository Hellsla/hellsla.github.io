VERDICT: FAIL
CONTENT-HASH: b58d852a2eedc3a6
(Audit, not a gate report. Hash from `units.py hash fy9-energia --lang fi-easy`, same at start and end; `practice.py hash` returns only the empty-input hash. Line numbers refer to `content/fi-easy/units/fy9-energia/sovella/review/packet-science.md`.)

## Critical
None.

## Major
- **s8 c, "reasonableness" criterion (l. 1941) and solution (l. 2647), A.** Average friction 59 N ≈ 13 % of weight is called "a reasonable magnitude for a wheeled board (rolling resistance and bearing friction)". That is wrong: a skateboard's rolling resistance is about 1–3 % of its weight, so 13 % is 4–10 times too large. The invented bar values (700/600/500 J over 3,4 m) give an unrealistic loss, and a rubric point rewards calling it reasonable. Fix: say the value is large for a wheeled board, or change the data or the path length. The same numbers are in fy2-1/kitka-pylvaat.

## Minor
- **Energy-chain figure, l. 219–225, A (rounding).** The labels do not add up stage by stage: 450 − 248 = 202 ≠ 203 and 203 − 4 = 199 ≠ 198. The exact values are 202,5 / 247,5 / 198,45 / 4,05. The text says the figure is to scale and that the outflows add up to the inflow.
- **aineisto solution, l. 480.** "Pylväiden yläreunat ovat ruudukon viivoilla" is false for P₃ = 140 MW, which lies between the gridlines (the SVG agrees with 140).
- **lataus, correct feedback, l. 578, B.** t = E/P = 5,0 h and 1,0 h treats the charger power as the power reaching the battery, although the task gives a common efficiency below 1. Either say "akkuun siirtyvä teho" or drop the efficiency sentence.
- **Virheet bullet, l. 276, causality (inherited from fi).** "Not equally valuable, therefore the numbers tell different things": they differ because they count different useful outputs (electricity alone or electricity plus heat). The value difference is a separate argument.
- **s7 b solution, l. 2548–2554.** "Energia matkaa kohti on myös voima": 600 N is battery energy per km, which includes drivetrain losses, not the resistive force. Call it an upper estimate.
- **s7 a, l. 2528.** "Näin pitääkin olla" (one car below and two above the mean) is not a law. Remove it.
- **s2 c, l. 2261.** A saving of 0,29 is called "noin kolmanneksen"; better "lähes kolmanneksen" or "noin 30 %".
- **s6 c, l. 2471.** Data have three significant figures (a), but the answer 290 MWh is justified by "85 %, two figures", while the rubric uses 289. Harmless, but inconsistent.

## Checked
I recomputed every number in one script (scratchpad `recompute_fy9.py`, my own formulas): hook, ketju, lt-2/4/5, aineisto (with SVG pixel scale: 400/350/150/140 MW), sauna, sähköauto, pelletti, hissi, tarkistus-1/2 and all their mistake values, s1–s9 all parts. s3 least-squares fit: k = −4,89, b = 92,8, 204 W/K, 230 kWh, T_bal = 16,5 °C; teacher.md's −8 °C extension (132 kWh, 4,1/3,7 MWh) is also correct. Everything else agrees. The figure generators fy2-1/kitka-pylvaat, fy2-3/graph-ab and fy2-4/grid hold the values the tasks read. Every choice item has exactly one correct option, and the distractor feedback is correct. Guardrails: no "muuttuu lämmöksi" outside quoted misconceptions, the heat pump has a lämpökerroin, and CHP efficiencies are kept apart. §12: tasks.json and inquiry.json have the same numbers, answers, points and correct options as the fi version, and the solutions' inline math is identical. The simplifications do not change the physics ("nimellisteho eli suurin teho" is C).

## Scores (1–5)
Definitions 5 · Models and conditions 4 · Causality 4 · Quantitative 5 · Internal consistency 4 · Assessment 4 · §12 physics fidelity 5
