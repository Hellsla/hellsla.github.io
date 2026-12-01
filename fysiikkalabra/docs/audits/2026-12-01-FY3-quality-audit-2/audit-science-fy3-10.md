VERDICT: PASS
CONTENT-HASH: ac57bc2c687ebeb0

## Blocking

## Polish
- lesson.md:161 — "kelvinlämpötila … keskimääräiseen liike-energiaan" holds for point particles; guardrails say translational motion — write "etenemisliikkeen keskimääräiseen liike-energiaan" (Minor).
- inquiry.json `punnitus-vertailu` correct feedback — "Erot ovat alle 1 % eli punnituksen hajontaa" asserts the cause; a difference inside the scatter cannot be shown, which is not proof of equality — "Erot ovat hajonnan suuruisia, joten mittaus ei osoita eroa" (Minor).
- inquiry.json `laske-r` Periaate — "sama kaikille ideaalikaasuille, koska kaasulait eivät riipu kaasun lajista" is circular; cite the equal m/M of four gases (Minor).
- lesson.md:122 figure helium-ilma — aria-label claims arrows to scale 2,7 : 1; drawn helium arrows vary (about 3 : 1) and several join particle to particle, reading as paths. Teacher-approved: note for a later figure round (Minor).
- inquiry.json `siirto` Järkevyys — state that 1,2 kg/m³ is at 20 °C, 101 kPa (Minor).

## Checked
- One script recomputed all numbers from task data: m/M 0,2075/0,2064/0,2076/0,2068 mol, R 8,32 and 8,302 with three unit mistakes, example 0,2073 mol/0,829 g/air 6,01 g, V_m 24,1 l, √(29/4) = 2,69.
- siirto 2645 kg (mistakes 9870, 2,64); virhe 1,22 → 0,0829 mol; check-c2 1,068; check-2 3,0 (2,25; 1,69); exit 0,601 mol; kertaus 150/67 kPa; Koe 2 N = 50 (70,7; 4,00; 0,50).
- taulukko pV/(NT) column correct; p values within scatter of model 1/2/4/1/5,14.
- sim.js: impulse per perimeter = NkT/A, v ∝ √T, exact thermalisation, isothermal piston and 2D model stated; exp-1/exp-2 isolate N, simState gives pMeasured and hitRate, N = 50 reachable.
- Every choice: exactly one correct option, distractor feedback right (pred-1 helium impulse vs. hit-rate argument correct).
- Mechanisms, model limits, absolute pressure and kelvins stated.
- Figures: mole-mass bars 4 : 29 : 44 to scale; paine-ja-tekijat 6/12/6/6 particles, half volume; helium-ilma 12 and 12.
- Evacuated-bulb weighing buoyancy-correct; invented data and model values labelled; scope inside FY3.

## Scores
- 1 Physics and mathematical correctness: 5 — every number recomputes; sim implements the law from counted wall hits.
- 6 Experimental reasoning (models, uncertainty): 4 — model and example data cleanly separated; one feedback reads "within scatter" as proof of equality.
- Findings: five Polish items, all Minor; no A or B.
