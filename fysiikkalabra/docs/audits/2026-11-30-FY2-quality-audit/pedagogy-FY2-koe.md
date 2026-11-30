VERDICT: PASS
CONTENT-HASH: de592b8af351e9f4

Audit (full), pedagogy role, of the FY2 Esimerkkikoe (70 p: Osa 1 20 p, Osa 2 choose 2 of 4 at 15 p, Osa 3 choose 1 of 2 at 20 p), from the packet and `docs/exam-guidelines.md`. PASS means no Critical finding; Major items are should-fix.

## Critical
None.

## Major
1. **No Osa 2 task with measurement uncertainty or reliability** — `tasks.json` fy2-k2…fy2-k5. Evidence: the guideline "Across the four tasks: at least one graph from data, one explanation part, one task with measurement uncertainty or reliability"; the graph (k4 a) and explanations exist, but "epävarmuu", "Delta x" and "Delta m" appear nowhere in the file, so a student who chooses any two never meets $\Delta x$ or reliability (FY2 builds on FY1 measurement and $\Delta x$). Fix: add a part to k4 (or replace k2 d) in which the monthly kWh readings carry a stated uncertainty and the student judges whether the difference of two months is real.
2. **The emission model of the last chapter is never calculated** — whole exam. Evidence: k3 c gives "puu noin $112\,\text{g/MJ}$, kevyt polttoöljy noin $74\,\text{g/MJ}$" but asks only "Millä edellytyksillä … Pohdi hiilen alkuperää, metsien kasvua"; k5 d and k4 d are qualitative; Osa 1 j is the only item on the greenhouse effect. The course goal "vertailla … ympäristövaikutuksiin liittyviä suuruusluokkia" has no numeric task, so a student can reach 70 p without computing $m = e \cdot E$. Fix: add a calc part to k3 (the annual emission of both boilers from 18 000 kWh, with the efficiencies) before the pondering part c.
3. **k3 c and k6 d give the structure of the answer** — `tasks.json` fy2-k3 c: "Pohdi hiilen alkuperää, metsien kasvua ja tarkastelujakson merkitystä" lists the three rubric points (2 + 1 + 2 p). The guideline says a demanding part names neither formula nor method. Fix: "Millä edellytyksillä … ? Perustele." and keep the three points in the rubric only.

## Minor
1. Osa 1 has no graph, figure, ranking, uncertainty or Sankey item (guideline item types: "choose the graph …", "the conclusion the data support with its uncertainty"); all ten items are text or arithmetic. Fix: replace item f (a recall of Olkiluoto 3's output, "1,6 GW") with a figure item (energy-flow diagram or a power curve).
2. Osa 1 chapter weighting: fy2-8 gets one item (j); fy2-6 gets two (f, h). Replace h or f with an emission-order-of-magnitude item.
3. fy2-k6 intro: "Suomessa on tuulivoimaa noin $9000\,\text{MW}$ ja ydinvoimaa noin $4400\,\text{MW}$" are real figures without source and year, though the course note requires a named source. Fix: add "(esimerkkiarvoja)" or cite Fingrid and the year.
4. fy2-k1 i: "Siirtohäviöt ovat 2,5 %" has no stated basis; mark it as an example.
5. fy2-k7 c: the model "pyöräilijä ei polje lainkaan" is contrived and the solution then notes that a real e-bike differs; give the student the assumption as an explicit "Oleta" line.
6. fy2-k7 d (6 p) scores "koko ketju" (2 p) and the claim in the model answer "kolmasosa ravintoenergian määrästä" without a calculation; ask for the number in part c so d uses it.

## Checked
Structure and point sums (20 + 4 × 15 + 2 × 20, max 70); k4 graph part has a bar chart justified in the rubric; Osa 3 tasks differ in kind (k6 data, k7 societal) and begin with an accessible part; distractors in Osa 1 are real errors (Wh/kJ, share of loss, power not energy); data labelled as example; numbers (k5 175 GWh and 8200 houses, k6 23,7 and 34,7 TWh, k3 4484 kg) recomputed; solutions have the seven steps; common mistakes are real.

## Scores
- 2 Conceptual clarity: 4
- 3 Pedagogical effectiveness: 4
- 4 Exercise quality and variety: 4
- 5 YO readiness: 3
- 6 Experimental reasoning and data analysis: 3
- 10 Accessibility and phone usability: not judged from the packet
