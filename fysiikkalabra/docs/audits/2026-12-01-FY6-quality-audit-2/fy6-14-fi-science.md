VERDICT: PASS
CONTENT-HASH: 45629dba57e420f0

## Blocking

## Polish
- inquiry.json:114 (`calc`), lesson.md:36, glossary.json:5142 (Minor; consistency of definitions). The threshold voltage is defined three ways. The theory says it is where the current starts to rise steeply (Si about 0,6–0,7 V). The calc box says "virta on 10 mA komponentin kynnysjännitteellä", which makes 0,70/1,90/2,90 V the threshold. The glossary says it is found by extrapolating the straight part of the curve, and its "eU ≈ hf" is photon physics from FY7/FY8, outside FY6. Fix: in `calc`, write "jännitteellä 0,70 V, 1,90 V tai 2,90 V" instead of "kynnysjännitteellä". Have the glossary owner drop the eU ≈ hf sentence and the extrapolation sentence, or say they are optional.
- lesson.md:17, :107 and inquiry.json:602 (Minor; causality, B). The text says the lamp "rajoittaa itse virtaansa" because its resistance grows as it heats. The main reason is simpler: the filament is a resistance sized for that battery voltage, so I = U : R stays moderate, while above the threshold the LED's current rises steeply. The heating only adds to this. In tarkistus-3, "noudattaa likimain Ohmin lakia, ja sen resistanssi kasvaa" partly contradicts itself. Fix: "Lampun lanka on paristolle mitoitettu vastus, joka rajoittaa virtaa; sen resistanssi vielä kasvaa langan kuumetessa." The sentence at :107 repeats :17 and can be removed.
- inquiry.json:190 (koe-2) (Minor). The reverse test runs at 5,0 V, which is about the reverse limit of a typical LED. The `model` box says so, but a student may still take "koko 5,0 V LEDin yli" as safe practice. Fix: use 3,0 V.
- lessons/FY6/fy6-14/lesson-answers.py:103, :108 (Minor). The script's "koe 3" and "koe 4" are inquiry's koe-4 (components) and koe-3 (panel). The numbers are right, but the labels are swapped. Fix: rename the comments and keys.

## Checked
- My own model recomputes every number and they all agree: red LED at 330 Ω gives 1,85→1,91 V and 3,49→12,39 mA (3,55×); koe-1 runs from 0,70 to 21,4 mA; at 5 V Si/red/blue give 13,0/9,40/6,44 mA.
- Panel: continuous MPP 4,96 V, 185 mA, 0,918 W, 26,8 Ω (text: about 5,0 V, 184 mA, 0,92 W, 27 Ω); U_t 6,00/5,72 V; 300 Ω gives 0,118 W; η = 15,3 %; 33 mA/cm² is realistic.
- Worked example 200 Ω, 0,080 W, power balance 0,12 W, 18 mA at 220 Ω; Etsi virhe 350/450 Ω, 15,6 mA; kertaus 200 Ω; siirto 24,76 W (24,8 W, 3 sf); tarkistus-3 2,5 A.
- The ominaiskäyrä, kenno and teho figures are to scale at 10 mA (0,70/1,90/2,90 V), I_k 200/100 mA, U_t 6,0/5,7 V and the MPP pixels.
- sim.js uses the same model as lesson-answers.py; simState holds UD, UR, I, Upv, Ipv, Ppv, Ik, Ut; the reverse case, no breakdown and the 20 mA warning are stated in `model`.
- The experiments lock the right controls; each varies only one parameter.
- Every prediction and check has exactly one correct option, and the distractor feedback is right.
- Exit ticket: the estosuunta answer and the reason I_k·U_t is not reached are correct.
- Scope: components only, no band theory; the breakdown condition is stated in the theory.

## Scores
- Dimension 1 (physics correctness): 5. Every number recomputes, and the models and their limits are stated where they are used.
- Dimension 6 (internal consistency, physics): 4. The threshold voltage has three different definitions, and the lamp's mechanism is explained differently in theory and tarkistus-3.
- Findings: four Minor, none Critical or Major. Two are B (the lamp's causality and the 5 V reverse test); the threshold definition and the lesson-answers labels are consistency issues.
