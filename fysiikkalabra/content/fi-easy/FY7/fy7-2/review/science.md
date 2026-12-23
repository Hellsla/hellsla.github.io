VERDICT: PASS
CONTENT-HASH: 52565f8e60a263b2

## Blocking
None.

## Polish
- inquiry.json (simulaatio, `model`; the same sentence is in content/fi) — the stated limit holds for launch speeds only: with E = 300 kV/m and B = 0 a proton launched at 2,0 · 10⁶ m/s reaches 4,1 · 10⁶ m/s, 1,4 % of c. The conclusion (classical mechanics is enough) stands. NYT: "Vauhdit ovat alle $1\\,\\%$ valon nopeudesta, joten klassinen mekaniikka riittää." -> UUSI: "Vauhdit ovat enintään noin $1{,}4\\,\\%$ valon nopeudesta, joten klassinen mekaniikka riittää."
- lesson.md (Massaspektrometri) — reads as a definition, but isotopes also differ in neutron number and stability (the hook calls carbon-14 radioactive). NYT: "Isotoopit ovat saman alkuaineen atomeja, jotka eroavat toisistaan vain massaltaan." -> UUSI: "Isotoopit ovat saman alkuaineen atomeja, joiden ytimissä on eri määrä neutroneja. Siksi niiden massat ovat erilaiset."

## Checked
- Read in full: lesson.md, inquiry.json, exit-ticket.json, meta.json, figures.json, lesson-answers.py, sim-spec.md, sim.js.
- Computed myself: force, radius and weight of the text's proton; r graph; worked example (3,00e5 m/s, 3,324e-26 kg, 20,01 u; neon-22 at 27,4 cm); kertaus and its distractors; virhe; siirto with both mistakes; tarkistus-3 with its mistake and the proton check; LHC energy; mass ratio 1837.
- By hand only: exit ticket 3,0e5 m/s.
- Simulation: own RK4 integration agrees with the page's simState (koe-1: 10,44 and 20,89 cm, speed unchanged; koe-2: deflection 0 for all four particles, 24,0 and 48,1 fN); field direction and charge sign flip the curve.
- Predictions, checks and feedback: one correct option each; experiments isolate the varied parameter.
- Figures viewed: force-dir, circle-path, r-graph, spectrometer, syklotroni, track-sign, four radius options: directions, equal opposite selector forces and radii right. The hero was partly covered in the capture; judged from its SVG.
- Not judged: the exercise set and its figures; source documents (CERN) were not opened.
