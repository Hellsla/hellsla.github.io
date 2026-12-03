VERDICT: PASS
CONTENT-HASH: 185e679af584e570

## Blocking

## Polish
- content/fi/FY1/fy1-4/exercises/solutions.md:120 — the L3-03 reasonableness check says "Lähekkäisten pisteiden virhe 20 %", but the task asks for a relative uncertainty (guardrail: virhe ≠ epävarmuus). (Minor) — fix: "suhteellinen epävarmuus 20 %".
- content/fi/FY1/fy1-4/exercises/solutions.md:189 — L3-04 explains the deviation with "kimmoisen alueensa yli", which points ahead to FY2/FY4 elasticity. It is qualitative and correct (C). (Minor) — optional: "jousi venyy pysyvästi, eikä venymä enää kasva tasaisesti".
- exercises.json L2-09 — the task asks for hourly observations from FMI, but the fallback table and the solution use 2-hour steps. This is harmless. (Minor) — optional: "tunnin tai kahden tunnin välein".

## Checked
- I recomputed all 18 numeric answers in one script with my own formulas, and all agree: L1-01 1,3; L1-02 27; L1-03 10; L1-04 −1,5; L1-05 4,8 g; L1-08 2,5; L1-09 121,5; L2-01 2,5; L2-02 3,89; L2-03 0,90; L2-04 1,757; L2-05 0,0797; L2-06 0,829; L2-07 2,894; L2-09 1,517; L3-01 −0,471; L3-02 2,0; L3-03 16; L3-04 0,0802; L3-05 15,8 %.
- Rounded answers fall within tolerance: 120 g for 121,5 g (−1,2 % of 4 %), 1,8 for 1,757, 1,5 for 1,517, 0,080 for 0,0797, 16 for 15,8.
- The solutions' line readings match least squares: L2-05 $b$ = 0,19 mm, L2-06 3,07 m at 5 s, L2-07 intercepts 0,27 g and 0,55 g, L3-04 residuals ≤ 0,24 mm inside 100–500 g and 3,5 / 12,6 mm above it, L2-02 2,93 m at 6 s (read as 2,9).
- L2-09 model values at 8, 10, 16 and 0 h (10,2 / 13,3 / 22,4 / −1,9 °C) are right, as are the two-hour steps 3,2 / 3,1 / 2,8 °C.
- L3-05: the steepest and shallowest lines do run through the point cloud; half the difference is the uncertainty, the solution says "ei takaa", and the least-squares slope 0,51 m/s lies inside the interval.
- Multiple choice: L1-06, L1-07 and L2-08 each have exactly one correct option, and every distractor's feedback is right.
- Guardrails: extrapolation is flagged (L2-02, L3-01, L2-09 d); an outlier is dropped only for a documented gross error (L1-06); density as the slope only for the same material (L1-07, L2-07); L1-09 uses MAFY's 2,70 g/cm³ for aluminium.
- Magnitudes are realistic: A4 sheet about 5 g, Al and Fe densities, cycling 9 km/h, kettle and coffee cooling.
- Every solution is complete: knowns, principle, symbolic solution, conversions, substitution, a reasoned rounding and a real reasonableness check.
- The figures give every value needed: scatter-points lists all six points in its description and has axes to 9 s; candle and spring-masses carry no numbers.

## Scores
- 1 Physics and mathematical correctness: **5**. Every answer reproduces from the task data, the models' conditions are in the tasks, and only terminology polish remains.
- 6 Experimental reasoning (physics): **5**. Data tasks cover fitting, intercept meaning, validity range and slope uncertainty; the invented data are labelled.

Findings: 3 Minor (no A or B).
