VERDICT: PASS
CONTENT-HASH: 2ebb112280ea05d7

## Blocking
(none)

## Polish
- inquiry.json (data, solution) — "Pienimmän neliösumman suoran kulmakerroin on 1,49 ± 0,03" and "kaksi merkitsevää numeroa" are not explained, and this is the Selkeä suomi version — drop the least-squares sentence or write "Tietokoneen laskema paras suora antaa 1,49 m/s".
- inquiry.json (data) — the solution says the graph reading is good to about 1 m, but the answer tolerance is 0,03 around 1,5. A student who reads 18,5 m gets 1,44 and may be marked wrong. Widen the tolerance (about 0,1) or tell the student to read to the nearest 0,5 m.
- lesson.md keskinopeus formula — the lesson writes $v_\text{k}$ but the glossary term keskinopeus uses $v_\text{ka}$. Pick one symbol.
- inquiry.json check-3, last criterion — "Käytän yksiköitä oikein: matka ja siirtymä kilometreinä" is not what the question asks. Replace it with "Sanon, että nouseva osa tarkoittaa menoa ja laskeva osa paluuta" (the model answer already says this).
- Workload — 3 predictions, 3 experiments, 2 interpret tasks, the worked example, Etsi virhe, Siirto, 20 exercises and 3 checks add up to more than an hour. The predictions that wait in the closed box, Etsi virhe and Siirto could be marked `optional`.

## Checked
- Path: hook (cyclist: matka 4 km, siirtymä 0), retrieval of s/t, predictions, experiments, theory, example, transfer, checks. The Miksi question is answered in the text and again in reflect and check-3.
- Slot goals: constant-velocity motion, graph analysis from data (robot's noisy data, fitting a line, choosing far-apart points) and vector notation (overline, signs) are all covered, with no extra content.
- Predictions: each has distinct, misconception-based options and feedback that repairs them. The figure options (captures #7–#10) are legible and need no label to answer; the correct option's feedback cites model values and comes only after the student commits.
- Experiments: tapaus is locked and t varies, with at least 2 rows. Values are consistent with the feedback (A and D both at 12 m at 6 s). Each can refute its prediction, and the sim says what the model leaves out.
- Simulation (captures #2–#5): picture, graph and readout are clear, and usage and assumptions sit in closed boxes. It is usable at 390 px.
- Figures (#6–#16): hero, displacement, round-trip, slope and jogger graph are near their paragraphs, with axes and units. The edestakainen graph is clear.
- The example has 7 stages, symbolic first, with a reasonableness check. It differs from the exercises and the siirto task.
- The siirto task has three hints, and its common mistakes are real (x=vt, full time, v given as the answer).
- The exit ticket tests the core ideas: signed displacement, slope, matka versus siirtymä.
- Finnish: grammar is correct and numbers carry units in LaTeX. Sentences are short and glossary terms are used.
- Hash unchanged at the end. I did not judge the exercise set (it is reviewed apart).
