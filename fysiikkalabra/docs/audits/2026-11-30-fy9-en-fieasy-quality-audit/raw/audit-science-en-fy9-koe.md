VERDICT: FAIL
CONTENT-HASH: 55cb1064d827b4e7

Audit of `content/en/units/fy9-koe` on `main` 2ba30863. The hash was the same at the start and at the end. The Finnish fixes have not landed yet: the en and fi numbers are identical.

## Blocking
1. Major (inherited from fi audit). unit.md "Graphs and formulas on the computer". The text defines "$\Delta y$ and $\Delta x$ are the differences of the vertical and horizontal coordinates", but figure `graph` labels the vertical leg "$\Delta x = 2.48\,\text{m}$" and gives "$k = \tfrac{\Delta x}{\Delta t}$". Here Δx is the horizontal difference in the text and the vertical one in the figure (A, internal consistency). Fix: as in fi, either "for a (t, x) graph k = Δx/Δt, vertical per horizontal", or generic axes in the figure.
2. Major (inherited from fi audit). The hook says "Both end up with the number $71$", but the Tutki task's Answer B gives "$7.1\,\text{N}$", and its model answer says that B's number is wrong. The two contradict each other. Fix: follow the fi rewrite (the hook becomes the scooter situation).

## Polish
3. Minor (English only, not in fi). teacher.md "Using the review test" says: "The chapters of FY7 are not on the site yet, so the feedback of the FY7 questions names only the module." This is false: the feedback of testi-19/20/21 links fy7-10, fy7-5 and fy7-4. The Finnish teacher.md no longer has this line. Fix: delete it.
4. Minor (inherited). s3 c says "two significant figures like … the time $6.0\,\text{h}$", but the time span is set by the task and is exact. The answer 1.5 W stands, because the mass 0.50 kg limits it.
5. Minor (inherited). s4 c gives "repeats whose mean is calculated" as a remedy for the meter's 0.001 kWh resolution. Repeats do not reduce a resolution limit; only a larger energy reading does.
6. Minor (inherited). testi-16 uses a "desk lamp", which is a mains device, with a multimeter in series. Use a battery or low-voltage lamp.
7. Minor (inherited). s2's Hyväksytään myös does not accept a (√L, T) graph, although aallot-s3 does.

## Checked
- I recomputed in one script: the worked example 4.7254 kWh, the time budget 360 min, testi-3…24 with every mistake value (2700 kg/m³; 0.60 kW; 26.25 MJ; 458.8 kJ; 277.4 kPa; 7.8125 m/s²; 8.9286 m/s; 0.7795 m; 72.0 Ω; 28.9°; 0.30 N; 656.5 nm), check-2 0.4444 m/s², and s1 a–e (36.2 kJ, 134 W, 214 W, 262.7 kJ, 12 %). For the s2 fit I got k 4.025 s²/m, b 0.062 s², g 9.81 m/s², intercept −1.5 cm and the single-point g 9.1 m/s². Also s3 c 1.455 W and s4 b 86.2 %. All agree.
- English against Finnish: every leaf of inquiry, tasks and exit ticket, plus the markdown sections and svg labels. There are 0 numeric differences apart from teacher.md (item 3, and a date format). The correct flags and points are identical. Translation terms are right (systematic/random/gross error, work function, centripetal acceleration as in the site's fy5-4 title, heat flow), and the translation introduces no physics error.

## Scores
- Dim 1 physics and mathematical correctness: 4
- Dim 4 exercise quality (physics): 4
- Dim 6 internal consistency, models and uncertainty: 3
