# Pedagogy audit: fy2-1 Energialajit ja energian säilyminen (full, round 1)
CONTENT-HASH: fd396222f0aa58af (start and end identical)

## Critical
None found.

## Major
None found.

## Minor
1. **inquiry.json, check-3 (Selitä)**: criterion 4 "Sanon, että kun energiaa sanotaan kuluvan, se tarkoittaa muuttumista muotoon, jota on vaikea hyödyntää" is not asked by the prompt ("Selitä ... miksi pomppiva pallo pysähtyy ... mitä energialajeja ... mitä säilymislaki sanoo"). The criterion assesses something the question does not request.
2. **inquiry.json, pred-1 / exp-1**: the prediction states Ep = 981 J and Ek = 0 and asks for the bottom; the correct option is derivable from the lesson's own hook without any model. exp-1 intro ends "Katso, mitä se kertoo" and the column E is introduced as "kolmen energian summa", which points to the conclusion before the student reads the table. Pred-2's correct option is also the only one naming conservation. Arguable, but weak as predictions "worth arguing about"; pred-2 (miksi liike loppuu, with the half-pipe-stores-it distractor) is the stronger one.
3. **inquiry.json, exit ticket Q2**: "Laskussa maksetaan siitä, että helposti hyödynnettävä sähköenergia muuttuu muiksi muodoiksi" is a loose account of billing (the meter counts energy transferred, kWh); a student may take it as the pricing rule.
4. **Workload**: Tutki holds two 3-row experiments, a conclusion, an interpret task; then Etsi virhe, siirto, example, four checks, exit ticket and 23 exercises. Optional flags help (kertaus, virhe), but the core path is near the upper end of one hour.
5. **Exercises inside the lesson (siirto)** solution järkevyys ("lihakset ovat tunnetusti tehottomia: pyöräilijä hikoilee") asserts without a figure; correct (85/420 = 20 %) but could say so.

## What works (verified)
- Slot goals met: potential, kinetic, radiant, chemical, nuclear, conservation as general principle; no E_k/E_p expressions, no W, no Q = cmΔT (FY2 scope kept). Prior (kilo) is real and retrieved through the ball.
- Opening question answered only after commitment; predictions gated by experiments (min 3), each wrong option's feedback repairs a named misconception (energy used up, only moving bodies have energy, friction stores it in the pipe). Sim values labelled model values; conclusion criterion 4 demands this.
- Worked example is staged in seven steps, with unit conversion and sig-fig reasoning; the common misconception (count only mechanical energy) is its own section. "Lämpö" vs "lämpöenergia" distinction made without FY3 content.
- Finnish clear; numbers with units in LaTeX in the text read; contact sheet shows hero, sim at 390 px with readout, boxes Käyttöohje/Mallin oletukset/Laskennan selitys closed, the sailyminen figure with 800 J bars legible and to scale.

## Checked
review/packet-pedagogy.md (lesson.md, inquiry.json, exercises, solutions, exit ticket, sim-spec); contact-1.png (captures 1-12 at 390 px). Did not open the simulation live or captures 13-71; judged inquiry mechanics from the packet's passing deterministic tests.

## Scores
- 2 Conceptual clarity: 5 - mechanism, figure, misconception section and example; heat/lämpöenergia distinction explicit.
- 3 Pedagogical effectiveness: 4 - full stage path with refutable evidence; pred-1 is easy and exp-1 hints at its result.
- 4 Exercise quality and variety: 4 - see exercises audit (two level 3 tasks are plug-in).
- 5 YO readiness: 4 - transfer task and written explain with criteria; written exam-style reasoning limited to check-3.
- 6 Experimental reasoning: 4 - model values labelled, three readings recorded, data task labelled simulated; no uncertainty discussion (not needed at FY2).
