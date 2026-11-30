VERDICT: PASS
CONTENT-HASH: c02a94dfa10b53bc

## Blocking

## Polish
- inquiry.json (activity `keskustelu`) — criterion 4 ("Erotan fysiikan tiedon arvovalinnoista…") is not asked by the prompt (it asks what is true and what is not in three claims), and the model answer to claim 2 uses uranium-mining impacts that the chapter text never states while the prompt says "luvun tiedoilla" — drop criterion 4 or add the question, and replace the mining example with one from the chapter (waste, accident risk, cost).
- inquiry.json `ennuste-1`, option "Ei yksikään, koska reaktori syöttää neutroneja ulkoisesta lähteestä" — its feedback argues from k = 0,80 dying out, which does not refute an external source (the model simply has none). Say that the model has no outside source and that a self-sustaining chain needs k = 1.
- inquiry.json `koe-1` — the readout shows k as a model formula value beside N, so the student can read k = 1,00 without reasoning from N. The intro could ask them to say, from N alone, which s keeps the count steady, then check against k.
- inquiry.json `tarkistus-2` — a symmetric split (118 + 118) is unlike real fission; add a one-line remark in the solution that the real products are unequal, which is why the graph estimate (about 210 MeV) differs from 173 MeV.
- lesson.md `### Ydinajatus` — the section holds fission, chain reaction, reactor and fusion (four ideas, five figures) in one theory heading. It is readable because of the `###` subheadings, but a student should be told at the start of the section that the formula comes later.

## Checked
- Learning path: the prerequisites suffice; the opening question (gram of U-235 vs 2,8 tonnes of coal) is answered in the formula section; the Finnish nuclear power and Onkalo goal is covered.
- Predictions: ennuste-1 (k = 1) and ennuste-2 (1,04^30) can be refuted by koe-1 and koe-2; the distractors are misconception-based (linear growth, "all 2,5", "1,25"); feedback names the model values.
- Simulation (390 and 1280 px captures): the reactor core, the graph with the model line, k and N readouts and the closed boxes Käyttöohje, Mallin oletukset and Laskennan selitys are clear; the 160-dot cap is stated; no clipping.
- Figures (contact sheet): hero, binding energy, fission, chain (k = 0,5, 1, 2), reactor, fusion, balance and Onkalo are recognisable and uncluttered; colour is paired with labels; the theory graph does not give the task graph's answer.
- Worked example: seven stages, one step each, symbolic before numeric, reasonableness check against the graph; "Etsi virhe" (missing neutron) tests a real error.
- Transfer (ITER) has three hints and two real-error mistake values; the checks cover concept, graph-reading calculation and explanation with observable criteria.
- Exit ticket tests moderator and fusion temperature, the lesson's core ideas.
- Numbers checked: 0,186 u gives 173 MeV; 0,08 %; 236 · 0,9 = 212 MeV; 1,04^30 ≈ 3,2; about 176 generations to 10^6; the 3,5 : 0,85 ratio.
- Finnish and workload: no wording errors found; the heavy parts (retrieval, reflect, Etsi virhe, tarkistus-3) are optional, so it fits one lesson.
