VERDICT: PASS
CONTENT-HASH: b30d96418838c078

## Blocking

## Polish
- lessons/FY3/fy3-9/sim.js:1187-1189 — `fi()` is never used, and line 1189 has a stray duplicate comment ("three significant figures") after `tx`. — Delete the dead helper and the duplicate comment. Nothing changes in the physics.
- content/fi/FY3/fy3-9/lesson.md:272 (absolute-zero aria-label) — "Mittauspisteet" names drawn, schematic points as if they were measured. — Say "pisteet" or "esimerkkipisteet" (data-provenance guardrail).

## Checked
- One script recomputed every number from the task data with my own formulas. These all agree with the lesson: kertaus (2,02 kN; p/A 5,05 MN), pred-1 (200 kPa, 5,00 J), pred-2 (60,2 ml, 0,171 ml/K, 110 ml distractor), the exp-2 question (0,171/50 = 3,41·10⁻³ = 1/293,15), ruisku (pV 5040/5050/5040/5430/5040, +7,7 %, 168 kPa), the worked example (1,036 l, +29 %, 80,8 kPa·l), Yleinen virhekäsitys (1,035 l, 3,5 %), pysähdy (313/293 = 1,07), virhe (40,4 and 252,5 kPa), siirto (1,069 l; mistakes 2,10 l and 1,07·10⁻³ m³; 71 %; 108 kPa·l), check-c2 (1,0999; 28/280,15), check-2 (120 kPa; mistakes 108 and 0,12), exit ticket (160 kPa).
- Every choice item has exactly one correct option. Each distractor is really wrong, and its feedback names the right cause: same speed at constant T, more frequent hits; Kelvin, not Celsius, ratios; heating in the fast compression rather than a leak.
- Each law is stated with its conditions where it is used. Boyle: fixed amount of gas, constant T, ordinary pressures, absolute pressure. V ∝ T and p ∝ T: fixed amount of a thin gas. The extrapolation to 0 K is called the model's prediction, and real gases condense first.
- Units are right: 1 kPa·l = 1 J, and Pa·m³ = J.
- Micro figure: 8 particles in both states, gas heights 570 : 285 px = 2 : 1, wall-hit marks 4 → 8, arrows the same length. It matches the text.
- boyle-graphs (pV = 2000 kPa·ml): all ten points and both curves land on their axes to within 1 px.
- absolute-zero figure: V/T and p/T are the same at both ends (0,00731 l/K; 0,369–0,370 kPa/K). Both lines pass through the origin; at 273 K the pressure is about 101 kPa.
- sim.js implements pV/T = const from 50 ml, 100 kPa and 293,15 K. Ranges: 250 kPa at 20 ml, 38,1–72,2 ml in the isobaric mode, at most 144 kPa in the isochoric mode; all fit the axes. The calc box tells the student that the pressure comes from the formula and is a model value. Particle speed ∝ √T, flash rate × flash size ∝ T/V. The speed control changes only the pace of the animation.
- exp-1 locks the mode and θ and varies only V. exp-2 locks isobaric p and varies θ. The adapter supplies p (Pa), constant (J), T, Vgas (ml) and VperT (ml/K), and these keys match the experiment tables.
- Scope stays within FY3's central contents (gas state changes; Boyle's law experiment). Glossary terms are used as defined.
