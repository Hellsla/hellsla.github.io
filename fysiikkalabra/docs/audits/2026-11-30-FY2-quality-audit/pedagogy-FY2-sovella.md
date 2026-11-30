VERDICT: PASS
CONTENT-HASH: 83530c0cd8777982

Audit (full), pedagogy role, from the packet alone: two tasks (fy2-s1 18 p, fy2-s2 14 p) and `docs/coverage/FY2.md`. PASS means no Critical finding; Major items are should-fix.

## Critical
None.

## Major
1. **fy2-s2 pays for form, not physics** — `tasks.json` fy2-s2 parts a and b. Evidence: part a criterion 1 "Molemmista lähteistä on lähdemerkintä … tekijä, otsikko, julkaisuvuosi, verkko-osoite ja lukupäivä" (1 p of 3) and part b criterion 2 "Kummankin lähteen luku on kirjoitettu oikein suureineen ja yksiköineen" (1 p of 3): points for copying out data. The task has no calculation, and unit conversion (b, criterion 3) is often unnecessary. It trains source criticism but demands little independent application of the module's physics. Fix: keep the source comparison, cut the citation and copying points to one, and add a part where the student uses one of the two numbers in a calculation (for example the annual emission of their own household, $m = e \cdot E$) and tests how much the difference between the sources changes the answer.
2. **Coverage gaps are not closed, and one is closed by tagging** — `docs/coverage/FY2.md` rows "Kuvaajat ja aineiston analyysi" and "Kokeellinen päättely" (each "ohut näyttö: 1 p") and "kuvaajan laatiminen aineistosta" (no Sovella task). The 1 p for experiment is fy2-s2 c, criterion "Luvun epävarmuus on arvioitu", tagged `experiment`; the 1 p for graph is fy2-s1 d, reading a table share ("talvella aurinkovoimasta tulee vain noin 4 %") tagged `graph`. Neither task has a graph, a measurement or a design. CLAUDE.md: a gap is closed by a better activity, not by tagging. Fix: give fy2-s1 a measured daily power curve (or the seasonal table as a bar chart) to read and sketch, or add an item in which the student draws the winter power duration of the wind turbines; leave the experiment tag out of s2 or add a measurement-design part.
3. **Parts a and b of fy2-s1 are level-2 chapter work** — `tasks.json` fy2-s1 a, b. Evidence: part a gives `E = k·P_n·t` via the definition of k ("voimalan vuoden keskiteho jaettuna nimellisteholla") and asks only "Kuinka monta tuulivoimalaa tarvitaan"; part b "$m = e \cdot E$" with the e column given. Together 6 p of 18 are single-step calculations. Fix: merge a and b into one part of 4 p, or make b select the three options itself.

## Minor
1. fy2-s1 solutions e: the model answer ends the counter-argument paragraphs with an orphan sentence, "Biomassan osuus energiasta on vain noin $11\,\%$." Fix: join it to the reply.
2. fy2-s1 solutions e/"Hyväksytään myös": the "kaksi biomassavoimalaa" alternative is given full marks though the 230 g/kWh factor is called an assumption; add what a student must say about it (the rubric line "ei väitä päästöttömäksi" does not cover this).
3. fy2-s1 criteria e: "Pisteen saa perusteluista, ei valitusta tuotantotavasta" is clear for the teacher, but the student sees only the 5-point list; add a visible "valitse yksi vaihtoehto" instruction.
4. fy2-s2: "Yleisiä virheitä" lists "tekoälyn vastaus" as a source error, but the task text never says so; say it in the task text.
5. Part d of fy2-s1: "noin $40$ aurinkopuistolla" hands the student the number that a derivation would produce; ask for the number of parks.
6. Course goals "energialajit", "hyötysuhde" and "energian siirtäminen" (central contents) are not required by either task; only the final chapter's content is practised. Fix in a later set: a transmission-loss or efficiency part inside fy2-s1.

## Checked
fy2-s1 is an unfamiliar authentic decision with source data, rising demand (a to e), no formula named, open answer with fair "Hyväksytään myös"; labelled example data and a real IPCC factor with a biomass caveat; numbers recomputed (28 turbines, 58,1 MW winter mean against 54,5 MW need, 7 MW calm output) match; common mistakes are real; fy2-s2 solution gives a worked structure with a labelled invented source; workload about 90–100 min for both, high for 1 op.

## Scores
- 4 Exercise quality and variety: 3
- 5 YO readiness: 4
- 6 Experimental reasoning and data analysis: 3
- 2 Conceptual clarity: 4
- 10 Accessibility: 4
