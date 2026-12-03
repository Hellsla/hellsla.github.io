VERDICT: PASS
CONTENT-HASH: 2d8ab788261cf4e2

## Blocking

## Polish
- content/fi-easy/FY1/fy1-4/exercises/solutions.md:191 — Minor (C/B): the solution states as fact that "Jousi ylikuormittuu eli venyy kimmoisen alueensa yli". The data show only that proportionality ends. Whether the spring is permanently deformed is not measured, and the proportionality limit is not the elastic limit. Fix: "todennäköisesti jousi venyy yli alueen, jolla venymä on verrannollinen kuormaan; pysyvän venymän voisi tarkistaa poistamalla kuorman".
- content/fi-easy/FY1/fy1-4/exercises/solutions.md:171 — Minor: the principle line gives the model as m = kV, but the reading line uses intercepts 0,3 g and 0,5 g (least squares: 0,27 and 0,55). Fix: "m = kV (suora kulkee likimain origon kautta)".
- content/fi-easy/FY1/fy1-4/exercises/solutions.md:231 — Minor (consistency with the lesson's "Mittauspisteitä ei yhdistetä toisiinsa"): L2-09 a) suggests a thin curve "niiden kautta". Fix: "pisteiden lomitse voi piirtää tasaisen käyrän, joka kuvaa vuorokausivaihtelua".
- content/fi-easy/FY1/fy1-4/exercises/solutions.md:120 — Minor (terms): "lähekkäisten pisteiden virhe 20 %" means the relative uncertainty of k in the worst case. Fix: "suhteellinen epävarmuus 20 %".
- exercises.json L2-05, L2-06, L2-07, L3-04 — Minor: their data tables read as real measurements and are not labelled as example data (L2-09 is labelled). This is acceptable for chapter exercises but inconsistent with how the lesson labels its data. Fix: optional "(esimerkkiaineisto)" in the captions.

## Checked
- All 20 numeric answers recomputed in one isolated script with my own formulas, independently of answers.py. All match exercises.json within tolerance, and answers.py prints the same values.
- Least-squares cross-checks: L2-05 0,0797 mm/g (b 0,19), L2-06 b 0,829 m, L2-07 2,707 and 7,835 g/cm³ (ratio 2,89), L3-04 first five points 0,0802 mm/g with residuals ≤ 0,24 mm and 3,5 / 12,6 mm above the line at 600 / 700 g, L3-05 15,8 % with a best slope of 0,51 m/s inside 0,40…0,55.
- L2-02: the least-squares s(8,0 s) is 3,89 m. Tolerance 0,08 gives 3,6…4,2 m, as the solution says.
- L2-09: k = 1,517 °C/h. The model values 10,2, 13,3, 22,4 and −1,9 °C are right, and the table is labelled as invented.
- L1-09: the MAFY aluminium value 2,70 g/cm³ gives 121,5 g. Tolerance 4 % accepts 1,2·10² g.
- Every choice task (L1-06, L1-07, L2-08) has exactly one correct option, and the distractor feedback is right.
- Rounding reasons cite the really limiting datum. Exact counts and set time spans are treated as exact.
- Every solution is complete: symbols first, conversions where needed (L2-01 km/min → m/s), and real reasonableness checks.
- Scope stays in FY1: linear models, slope and intercept, extrapolation flagged (L3-01, L2-02, L3-04), nothing from later courses.

## Scores
- 1 Physics and mathematical correctness: 4/5. Every answer recomputes. The findings are wording and term imprecisions with no wrong result.
- 6 Experimental reasoning (physics): 4/5. Fitting, the validity range and the steepest/shallowest-line uncertainty are taught well. Data labelling is uneven.
