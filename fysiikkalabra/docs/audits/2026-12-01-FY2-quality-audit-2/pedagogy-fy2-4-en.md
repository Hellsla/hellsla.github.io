VERDICT: FAIL
CONTENT-HASH: d454ef7be6e7c296
EXERCISES-HASH: f6e0c13fb90edba1
MODE: audit (full), item fy2-4 (en), lesson and exercise set. FAIL because of Major 1: under the gate criteria "an experiment that cannot refute its prediction" is Blocking; the lesson itself admits it.

## Critical
(none)

## Major
1. [Major] Inquiry koe-1 and koe-2 cannot refute ennuste-1 and ennuste-2. The simulation fixes efficiency as an input ("In the model, each device has a constant efficiency") and prints it before any measurement: the readout in the capture fy2-4-exp-koe-2-390-1 shows "Efficiency (typical value) η = 5 %", "P_a = 2 W", and the diagram is labelled "η = 5 %". A student who predicted "Efficiency decreases, because the lamp heats up for longer" is not tested: the feedback of ennuste-2 itself says "the model of the simulation assumes that efficiency is constant, so it cannot test this" and "it only repeats the assumption". For ennuste-1 the experiment shows the model's 25 % ("a typical efficiency that it receives as initial data"), which is a reveal, not evidence; the numeric question then asks for E_h : E_o from a table whose values are the input times 0.75. The prediction 2 result is also algebra the student already holds from the prerequisite (E = P t, time cancels), so it is not a prediction to argue about. Fix: replace koe-2 by data with a real measured transient (a table where E_a : E_o changes for the first seconds and then settles), or make the efficiency hidden until the student computes it from E_o and E_a, and let a prediction concern something the data can contradict (for example which of two devices wastes more at the same power).

## Minor
1. [Minor] lesson.md "Efficiency is the share of useful energy in the energy taken by the device. Efficiency is at most 100 % ..." — one paragraph of 152 words with four ideas (definition, upper limit, real devices, heater, motor, table intro); house limit about 120 words. Split at "In an electric heater ...".
2. [Minor] lesson.md "The multiplication does not change the number, because 1 % = 0.01 and so 100 % = 100 · 0.01 = 1" — beside "0.30 · 100 % = 30 %" this reads as contradictory to a first-time student (the number changes from 0.30 to 30). Say that the value stays the same and only the way of writing changes.
3. [Minor] lesson.md "an electric motor reaches about 90 %, but a lamp and a combustion engine stay clearly below 100 %" — 90 % is also below 100 %; the contrast is 90 versus 5 and 25. Rewrite.
4. [Minor] Notation in English: the subscripts E_a, E_o, E_h ("taken", "useful", "losses") carry no mnemonic for an English reader (a = useful? o = taken?). Needs a line that names each at first use or a consistent house decision across languages; "energy taken" and "power taken" are also unusual for "input energy".
5. [Minor] Glossary: the packet lists "efficiency, useful energy, losses" as not yet in glossary.json, so the terms have no agreed definition for the three languages.
6. [Minor] Exercises L3-01, L3-02, L3-03 are not reasoning: A/B ratio from two efficiencies, P_a t solved for t, and a figure read plus one subtraction (L3-03 repeats the figure read of L2-09). Only L3-04 (two cars, the energy taken and useful energy compared) and L3-05 (error in "E_h : E_o = 70 %", then yearly cost) work at level 3. L3-04: "The examination covers only the cars' own use of energy" should say "the task".
7. [Minor] Exercises L1-01 to L1-05, L1-07, L1-08 are the same one-step ratio with different numbers; acceptable for level 1, but one could ask for a conceptual item (L1-06 is the only one besides L1-09 lookup).

## Checked
- Opening question and hook answered: heat as loss, efficiency as a measure; the purpose-dependent loss (heater versus lamp) is met head-on in text, pysahdy and tarkistus (check-patteri).
- Misconception coverage: energy disappears (Common misconception, tarkistus-1), high power means efficient (Common misconception), ratio inverted (virhe, tarkistus-2 mistakes 125), L2-08 error-spotting by line, L3-05 loss share versus efficiency.
- Worked example: seven stages, symbols before numbers, units converted, two significant figures argued, reasonableness by 10 %.
- Workload: 2 predictions (1 optional), 1 sim with 2 experiments, example, error item, transfer, 4 checks; one lesson.
- Exercise counts 9/9/5 above minimum; solutions staged; recomputed L3-04 (53,3 kWh : 17 kWh = 3,1) and L3-05 (9 W, 6,9 kWh) correctly.
- Opened: koe-2 capture 390 px (controls and readout legible, fixed device and power greyed). Not opened: the simulation interactively.

## Scores
2 Conceptual clarity 4 · 3 Pedagogical effectiveness 3 (evidence cannot refute the predictions) · 4 Exercise quality and variety 4 (L3 partly plug-in) · 5 YO readiness 4 · 6 Experimental reasoning 3 (a model's constant is read back as a measurement; the data are labelled model values, but nothing the student does can falsify it)
